import time
import subprocess
from pathlib import Path

import imageio_ffmpeg
import numpy as np
import soundfile as sf
import whisper


audio_file = Path("audio/clip_10s.wav")

if not audio_file.exists():
    raise FileNotFoundError(f"Audio file not found: {audio_file}")

ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

audio_start = time.perf_counter()
process = subprocess.run(
    [
        ffmpeg_path,
        "-i", str(audio_file),
        "-f", "s16le",
        "-ac", "1",
        "-ar", "16000",
        "-",
    ],
    capture_output=True,
    check=True,
)

audio = np.frombuffer(process.stdout, dtype=np.int16)
audio = audio.astype(np.float32) / 32768.0
audio_end = time.perf_counter()

model_name = "medium"
load_start = time.perf_counter()
model = whisper.load_model(model_name, device="cpu")
load_end = time.perf_counter()

transcription_start = time.perf_counter()
result = model.transcribe(audio, fp16=False)
transcription_end = time.perf_counter()

transcription_time = transcription_end - transcription_start
audio_data, sample_rate = sf.read(str(audio_file))
audio_duration = len(audio_data) / sample_rate
rtf = transcription_time / audio_duration

print(f"Model: {model_name}")
print(f"Model loading time: {load_end - load_start:.2f} seconds")
print("\n--- Benchmark Results ---")
print(f"Audio duration: {audio_duration:.2f} seconds")
print(f"Audio preparation time: {audio_end - audio_start:.2f} seconds")
print(f"Transcription time: {transcription_time:.2f} seconds")
print(f"RTF: {rtf:.3f}")
print(f"Transcribed text: {result['text']}")

