# Whisper benchmark comparison

## Fresh verification run

Both scripts were run on the same 10-second WAV clip, using the `medium` model on CPU. OpenAI Whisper used `fp16=False` (FP32-style CPU execution). Faster-Whisper used `compute_type="int8"`. Because the compute precision and decoding implementations differ, this is a comparison of the tested configurations, not a controlled numerical-precision comparison.

| Engine | Model | Audio | Device | Transcription time | RTF | Model load time |
|---|---|---:|---|---:|---:|---:|
| OpenAI Whisper | medium | 10.00 s | CPU | 67.84 s | 6.784 | 26.03 s |
| Faster-Whisper | medium | 10.00 s | CPU / INT8 | 16.09 s | 1.609 | 7.68 s |

Faster-Whisper took approximately 4.2 times less transcription time in this run (`67.84 / 16.09`). Both runs produced the same transcript:

> Do you enjoy reading printed books or ebooks? I like reading physical books. I can hold the book and turn pages. It feels good. Sometimes I read PDFs on my phone.

The RTF formula is:

```text
RTF = transcription time / audio duration
```

An RTF below 1 means the measured transcription interval is shorter than the audio duration. Both fresh medium-model runs were above 1, so neither configuration processed this clip faster than real time.

## Existing recorded comparison

The source Faster-Whisper project also contained a historical `benchmark_report.md` with Tiny, Base, and Medium results for 3-second and 10-second clips. That report was inspected but not copied verbatim because it contains machine-specific details and records conditions that are not identical between engines. The fresh 10-second run above is the directly verified result added to this repository.

## Methodology limitations

- Only one fresh run per engine was used here.
- OpenAI Whisper and Faster-Whisper used different CPU compute configurations.
- Model loading includes cached model initialization for these runs, but initial download time can be much larger.
- Only a 10-second prerecorded clip was compared.
- No Word Error Rate or manually scored accuracy evaluation was performed.
- The benchmark measures offline transcription, not live microphone streaming.


## Additional 3-second run (current Windows CPU environment)

| Implementation | Model | Load time | Transcription time | Audio duration | RTF |
|---|---|---:|---:|---:|---:|
| OpenAI Whisper | medium, CPU, fp16=False | 70.98 s | 74.19 s | 3.00 s | 24.729 |
| Faster-Whisper | medium, CPU, int8 | 21.92 s | 102.51 s | 3.00 s | 34.170 |

Both measurements were executed once on the current Windows environment. They are not a repeated-run average and do not represent the separate Mac and Dell Latitude 7440 acceptance environments. No unexecuted measurements are inferred.
