<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# 01 - Fast speech-to-text on an Apple Silicon Mac (MLX Whisper)

## The problem
`faster-whisper` (the usual Wyoming Whisper server) runs on the CPU. On an M4 Mac it took **1.7 s per phrase**, and
**7.9 s** for the first phrase after a quiet spell. With a voice assistant, that's the gap between you finishing a
sentence and anything happening.

## What we did
A small Wyoming server ([mlx_server.py](mlx_server.py)) that runs **Whisper large-v3-turbo on the Mac's GPU** through
Apple's MLX. Same accuracy (10/10 on our test phrases), **0.9 s per phrase**. Home Assistant sees it as an ordinary
Wyoming speech-to-text service - just point the Wyoming integration at `<mac>:10300`.

## The trap: words out of thin air
We give Whisper an **initial prompt** - a list of our own commands and names - so it spells them right. Side effect:
fed near-silence or room hiss, Whisper "hears" the prompt and returns things like *"Radio 2, Classic FM, the old
radio."* The server has three guards:

1. **Silence gate** - if the loudest 30 ms is below `MIN_RMS` (about -44 dBFS), return nothing.
2. **Silero speech detection** (the same detector `faster-whisper --vad-filter` uses) - no speech found, return nothing.
3. **Whisper's own no-speech score** - segments with `no_speech_prob >= 0.6` are dropped.

## The vocabulary prompt
Put your own phrases in `~/stt-mlx/initial-prompt.txt` - see [initial-prompt.example.txt](initial-prompt.example.txt).
Commands people actually say beat a long word list. Adding "Volume up. Bedroom off." fixed "Pull him up" and
"Bad dream off".

## Install (macOS)
```bash
python3 -m venv ~/stt-venv && ~/stt-venv/bin/pip install mlx-whisper wyoming faster-whisper numpy
~/stt-venv/bin/python mlx_server.py --port 10300      # first run downloads the model (~1.6 GB)
```
To run it at boot, use a LaunchDaemon ([com.example.whisper-mlx.plist](com.example.whisper-mlx.plist)) with
`KeepAlive` and `HF_HUB_OFFLINE=1` once the model is downloaded (so a dead internet line can't stop it starting).

**Keep it warm:** macOS lets an idle model fall out of fast memory. A tiny job that sends one second of silence
every 4 minutes keeps the first-phrase time at 0.9 s instead of several seconds.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
