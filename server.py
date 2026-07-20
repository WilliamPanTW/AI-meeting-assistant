import os
import threading
import numpy as np
import soundcard as sc
from flask import Flask, jsonify, request
from faster_whisper import WhisperModel
import warnings
from soundcard import SoundcardRuntimeWarning 
import ollama

warnings.filterwarnings("ignore", category=SoundcardRuntimeWarning)
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"

# ------------------------------
# Whisper Model Initialization
# ------------------------------
model_size = "small.en"
model = WhisperModel(model_size, device="cuda", compute_type="float16")

SAMPLE_RATE = 16000
CHUNK_SIZE = 16000
BUFFER_SECONDS = 1
TRANSCRIBE_EVERY = 1

speaker = sc.default_speaker()
is_recording = False
recording_thread = None

# Shared buffer for live updates and full meeting text
live_transcriptions = []
full_meeting_text = []

app = Flask(__name__)

# ------------------------------
# Function to generate prompt for meeting minutes
# ------------------------------
def generate_meeting_prompt(full_text):
    return f"""
You are a meeting assistant.
Summarize the following speech into short, simple meeting minutes
and list any actions to do. Keep it concise.

Meeting text: "{full_text}"
"""

# ------------------------------
# Recording and Transcription
# ------------------------------
def record_and_transcribe():
    global is_recording, live_transcriptions, full_meeting_text

    buffer = np.zeros((0, 1), dtype=np.float32)
    print("Recorder thread started.")

    with sc.get_microphone(id=str(speaker.name), include_loopback=True).recorder(
        samplerate=SAMPLE_RATE
    ) as recorder:

        while is_recording:
            data = recorder.record(numframes=CHUNK_SIZE)
            mono_data = data[:, 0].reshape(-1, 1)
            buffer = np.vstack((buffer, mono_data))

            if buffer.shape[0] >= SAMPLE_RATE * TRANSCRIBE_EVERY:
                audio_segment = buffer[-SAMPLE_RATE * BUFFER_SECONDS:, 0]
                segments, _ = model.transcribe(
                    audio_segment,
                    language="en",
                    beam_size=5,
                    vad_filter=True,
                )

                for seg in segments:
                    text = seg.text
                    # Add only transcription for live update
                    live_transcriptions.append(text)
                    full_meeting_text.append(text)
                    print("Transcribed:", text, flush=True)

                buffer = buffer[-SAMPLE_RATE * BUFFER_SECONDS:, :]

    print("Recorder thread stopped.")

# ------------------------------
# Flask Endpoints
# ------------------------------
@app.route("/start", methods=["POST"])
def start():
    global is_recording, recording_thread, live_transcriptions, full_meeting_text

    if not is_recording:
        is_recording = True
        live_transcriptions = []
        full_meeting_text = []
        recording_thread = threading.Thread(target=record_and_transcribe)
        recording_thread.start()
        return jsonify({"status": "recording started"})

    return jsonify({"status": "already recording"})

@app.route("/stop", methods=["POST"])
def stop():
    global is_recording

    if is_recording:
        is_recording = False

        # After stop, generate full meeting summary using Ollama
        try:
            full_text = " ".join(full_meeting_text)
            prompt = generate_meeting_prompt(full_text)
            response = ollama.chat(
                model="qwen3:1.7b",
                messages=[{"role": "user", "content": prompt}]
            )
            meeting_summary = response["message"]["content"]
        except Exception as e:
            meeting_summary = f"Ollama error: {e}"

        return jsonify({"status": "recording stopped", "summary": meeting_summary})

    return jsonify({"status": "not recording"})

@app.route("/live", methods=["GET"])
def live():
    # Return only live transcriptions
    return jsonify(live_transcriptions)

@app.route("/")
def home():
    return open("index.html").read()

if __name__ == "__main__":
    app.run(port=5000, debug=False)
