from faster_whisper import WhisperModel
import time
from pathlib import Path
import soundfile as sf

# 1. Define audio file
#audio_file = Path("audio/clip_3s.wav")
audio_file = Path("audio/clip_10s.wav")

# 2. Check whether audio file exists
if not audio_file.exists():
    raise FileNotFoundError(f"Audio file not found: {audio_file}")

print("Audio file found successfully!")
# 3. Select model
model_name = "medium"

# 4. Measure model loading time
load_start = time.perf_counter()

model = WhisperModel(
    model_name,
    device="cpu",
    compute_type="int8"
)

load_end = time.perf_counter()

model_loading_time = load_end - load_start

print(f"Model: {model_name}")
print(f"Model loading time: {model_loading_time:.2f} seconds")
# 5. Measure transcription time
transcription_start = time.perf_counter()

segments, info = model.transcribe(
    str(audio_file),
    beam_size=5
)

# Faster-Whisper uses lazy generation.
# Convert segments into a list to complete transcription.
segments = list(segments)

transcription_end = time.perf_counter()

transcription_time = transcription_end - transcription_start

# 6. Combine all segment text
transcribed_text = " ".join(
    segment.text.strip() for segment in segments
)

print(f"Transcription time: {transcription_time:.2f} seconds")
print(f"Transcribed text: {transcribed_text}")
# 7. Calculate audio duration
audio_data, sample_rate = sf.read(str(audio_file))

audio_duration = len(audio_data) / sample_rate

# 8. Calculate RTF
rtf = transcription_time / audio_duration

# 9. Display benchmark results
print("\n--- Faster-Whisper Benchmark Results ---")
print(f"Audio duration: {audio_duration:.2f} seconds")
print(f"Model loading time: {model_loading_time:.2f} seconds")
print(f"Transcription time: {transcription_time:.2f} seconds")
print(f"RTF: {rtf:.3f}")
print(f"Transcribed text: {transcribed_text}")
