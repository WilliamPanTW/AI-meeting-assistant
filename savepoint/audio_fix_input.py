import os
import torch
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

from faster_whisper import WhisperModel

model = WhisperModel("tiny.en", device="cuda", compute_type="float16")
# tiny.en , base.en , small.en , medium.en
segments, _ = model.transcribe("indi.wav", language="en", beam_size=5)

for s in segments:
    print(s.text)


# print("CUDA available:", torch.cuda.is_available())
# print("GPU name:", torch.cuda.get_device_name(0) if torch.cuda.is_available() else "No GPU")
# print(torch.__version__)
