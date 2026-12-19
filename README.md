<img src="assets/btb-logo.png" alt="BlueTECHBureau" width="72" align="right">

# Jarvis Cookbook - a fully local voice assistant on Home Assistant

Recipes from building **"Jarvis"**: a British-butler voice assistant that runs entirely in the house. Home Assistant
handles the house, a local LLM (Ollama) answers questions, speech recognition runs on an Apple Silicon Mac, and the
voice satellites are Linux devices running [Linux Voice Assistant](https://github.com/OHF-Voice/linux-voice-assistant)
(old Echo Shows, Raspberry Pis). Nothing goes to the cloud.

Each folder is one problem we hit, what we found, and how we fixed it. Take what's useful.

| # | Recipe | What it fixes |
|---|--------|---------------|
| 01 | [Fast speech-to-text on a Mac (MLX Whisper)](01-mlx-speech-to-text/) | 0.9 s per phrase instead of 1.7 s, and no "phantom words" from background hiss |
| 02 | [Volume 1 to 10 by voice](02-volume-1-to-10/) | "volume up", "set the volume to 6" - and the reply plays at the *new* level |
| 03 | [Room off, except the Christmas lights](03-room-off-except-christmas/) | "bedroom off" turns off *everything* in the room, answers instantly |
| 04 | ["Could you say it again?" dead end](04-say-it-again-fix/) | Why a retry after the LLM asks you to repeat skips all your local commands - and the fix |
| 05 | [Barge-in and a "heard you" ding](05-lva-barge-in-and-ding/) | Say "Hey Jarvis" to interrupt a long answer; a small ding when the wake word is accepted |
| 06 | [Long-term memory](06-long-term-memory/) | Recall by meaning ("who has the key?" finds "the spare key is with Mary") and facts noticed without saying "remember" |
| 07 | [Local LLM prompt rules](07-llm-prompt-rules/) | Stop a small local model *pretending* it turned something on |

## The setup these were built on

- **Home Assistant OS** with Assist pipelines; "Prefer handling commands locally" ON
- **Ollama** on an Apple Silicon Mac (M4), model `qwen3:8b`; `nomic-embed-text` for memory
- **Piper** text-to-speech (any Piper voice works; no voice model is included here)
- **Linux Voice Assistant** (LVA) satellites, wake word "Hey Jarvis" (microWakeWord)
- Home Assistant Labs **wake word second verification** ("Voice Support" app) on the satellites

Versions matter for the patches in 04 and 05 - they target LVA `2.2.2.dev5` (December 2026) and say what they look for,
so they refuse to apply rather than break something if the code has moved on.

## Ground rules we learned the hard way

- **Never make a test louder.** Volume tests set a level to the value it already has.
- **Answer first, act second** for anything slow (TVs take seconds to confirm).
- **A reply that ends with "?" changes how Home Assistant routes the next turn** - see recipe 04.
- Everything here **fails safe**: patches back up first, refuse to apply twice, and can be switched off with an
  environment variable.

## Credits, licences and trademarks

This cookbook contains only our own write-ups and code. It does **not** include anyone else's software, models,
voices or sounds - you install those yourself from their own projects, under their own licences:

- [Home Assistant](https://github.com/home-assistant/core) and
  [Linux Voice Assistant](https://github.com/OHF-Voice/linux-voice-assistant) - the patch scripts in 04 and 05 change
  files in your own copy of Linux Voice Assistant; the patched files stay under that project's licence.
- [Whisper](https://github.com/openai/whisper), [MLX Whisper](https://github.com/ml-explore/mlx-examples),
  [faster-whisper](https://github.com/SYSTRAN/faster-whisper), [Silero VAD](https://github.com/snakers4/silero-vad),
  [Wyoming](https://github.com/OHF-Voice/wyoming)
- [Ollama](https://github.com/ollama/ollama) and the models it downloads (`qwen3:8b`, `nomic-embed-text`) - each
  model has its own licence; check it before you use one.
- [Piper](https://github.com/OHF-Voice/piper1-gpl) text-to-speech - check the licence of whichever voice you choose.

"Jarvis" is just the nickname of our home assistant. This project is not affiliated with, endorsed by or connected
to Marvel, Disney, the Open Home Foundation, Apple, Amazon or any other company. All product names and trademarks
belong to their owners and are used only to say what the recipes work with.

---
© 2026 BlueTECHBureau · Pól Hayes. Released under the MIT licence - see [LICENSE](LICENSE).
