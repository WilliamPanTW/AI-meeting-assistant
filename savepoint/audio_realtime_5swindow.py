import os
import torch
import numpy as np
import soundcard as sc
from faster_whisper import WhisperModel
import warnings
from soundcard import SoundcardRuntimeWarning

warnings.filterwarnings("ignore", category=SoundcardRuntimeWarning)
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"

# Whisper model
model_size = "small.en"
model = WhisperModel(model_size, device="cuda", compute_type="float16")

# === NEW SETTINGS ===
SAMPLE_RATE = 16000          # 16 kHz audio
CHUNK_SIZE = 16000           # 1-second chunk
BUFFER_SECONDS = 5           # 5-second context window
TRANSCRIBE_EVERY = 1         # Transcribe every 1 second

speaker = sc.default_speaker()
buffer = np.zeros((0, 1), dtype=np.float32)

print("Streaming audio at 16 kHz, 1 chunk per second. Press Ctrl+C to stop.")

try:
    with sc.get_microphone(id=str(speaker.name), include_loopback=True).recorder(samplerate=SAMPLE_RATE) as recorder:
        while True:

            # Record **exactly 1 second**
            data = recorder.record(numframes=CHUNK_SIZE)

            mono_data = data[:, 0].reshape(-1, 1)
            buffer = np.vstack((buffer, mono_data))

            # Trigger every 1 second
            if buffer.shape[0] >= SAMPLE_RATE * TRANSCRIBE_EVERY:

                audio_segment = buffer[-SAMPLE_RATE * BUFFER_SECONDS:, 0]

                segments, _ = model.transcribe(audio_segment,
                                               language="en",
                                               beam_size=5)

                for seg in segments:
                    print(seg.text, end=' ', flush=True)

                buffer = buffer[-SAMPLE_RATE * BUFFER_SECONDS:, :]

except KeyboardInterrupt:
    print("\nStopped transcription.")
