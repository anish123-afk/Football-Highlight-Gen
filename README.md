<div align="center">

# ⚽ AI Football Highlight Extractor

**Automatically detect and clip exciting moments from match footage — powered by audio energy analysis.**

*No manual scrubbing through hours of footage. Just point it at a video and let the crowd noise do the talking.*

<br>

</div>

---

## What is this?

This project analyzes the audio track of a football match video to automatically find and extract highlight moments — goals, big chances, crowd roars — without watching the whole match yourself.

The idea is simple: exciting moments are almost always accompanied by a spike in crowd and commentator volume. By measuring audio loudness (RMS energy) over time and finding the peaks, the script can pinpoint those moments and cut short clips around each one automatically.

---

## How It Works

| Step | What happens |
|---|---|
| Extract audio | Pulls the audio track out of the input video with MoviePy |
| Load waveform | Loads the audio and plots the raw waveform with Librosa |
| Compute RMS energy | Measures loudness over time using Librosa's RMS feature |
| Detect peaks | Finds loud moments using SciPy's peak-detection algorithm |
| Extract clips | Cuts a ~35 second clip around each detected peak and saves it |

---

## Project Structure

```
highlight-extractor/
│
├── input/
│   └── input.mp4         # Your match video goes here
├── output/                # Extracted highlight clips are saved here
├── highlight_extractor.py # Main script
└── README.md
```

```

| Parameter | What it does | Adjust if... |
|---|---|---|
| `height` | Minimum loudness required to count as a highlight | Too many false positives → increase it. Missing real highlights → decrease it. |
| `distance` | Minimum spacing (in frames) between two detected peaks | Getting duplicate clips from one moment → increase it |

Clip length is set in `extractClips()`:

```python
start = max(0, time - 15)
end = min(video.duration, time + 20)
```
Adjust the `15` and `20` to change how much footage is captured before/after each peak.

---

## Future Improvements

- [ ] Combine audio spikes with scene-change detection (PySceneDetect) to reduce false positives
- [ ] Auto-cleanup of the extracted `input_audio.wav` file after processing

---

## Dependencies

| Package | Purpose |
|---|---|
| `moviepy` | Extracts audio and cuts video clips |
| `librosa` | Loads audio and computes RMS energy |
| `scipy` | Peak detection on the loudness curve |
| `numpy` | Numerical processing |
| `matplotlib` | Waveform and RMS visualization |

---

