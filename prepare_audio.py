from pathlib import Path
import re
import subprocess

import imageio_ffmpeg


ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
audio_folder = Path("audio")
mp3_files = list(audio_folder.glob("*.mp3"))

if not mp3_files:
    raise FileNotFoundError("No MP3 file found in audio folder.")

source_file = mp3_files[0]
result = subprocess.run(
    [ffmpeg, "-i", str(source_file)],
    capture_output=True,
    text=True,
)

match = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", result.stderr)
if not match:
    raise ValueError("Could not determine audio duration.")

hours, minutes, seconds = match.groups()
duration = int(hours) * 3600 + int(minutes) * 60 + float(seconds)
print(f"Input file: {source_file.name}")
print(f"Audio duration: {duration:.2f} seconds")

if duration < 10:
    raise ValueError("Audio must be at least 10 seconds long.")

for clip_length in [3, 10]:
    output_file = audio_folder / f"clip_{clip_length}s.wav"
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-i", str(source_file),
            "-t", str(clip_length),
            "-vn",
            "-acodec", "pcm_s16le",
            str(output_file),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    print(f"Created: {output_file}")

print("Audio preparation completed!")

