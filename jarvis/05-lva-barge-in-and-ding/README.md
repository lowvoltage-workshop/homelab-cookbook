<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# 05 - Barge-in and a "heard you" ding (Linux Voice Assistant)

Two small patches for [Linux Voice Assistant](https://github.com/OHF-Voice/linux-voice-assistant) `2.2.x`. Both back
nothing up themselves - **copy your LVA folder first** - but both refuse to apply if the code they expect isn't there,
and both refuse to apply twice.

## Barge-in: "Hey Jarvis" interrupts a long answer
Normally wake word detection is paused for the whole conversation, so you have to sit through a long reply.
[patch_bargein.py](patch_bargein.py) keeps the wake word listening **while a reply is playing** (still paused while the
mic is streaming your command), and on a wake word it stops the reply and starts a new request 0.6 s later.
Works in both the standard and the second-verification pipeline. Turn it off with `BARGE_IN=0`.

## A small ding when the wake word is accepted
With Home Assistant Labs' **wake word second verification**, LVA starts streaming straight away and plays no wake
sound - so if you're not looking at the screen you don't know you were heard.
[patch_ding.py](patch_ding.py) plays LVA's own `sounds/wake_word_triggered.flac` **the moment Home Assistant accepts
the wake word** - after verification, so the TV saying "Jarvis" doesn't ding. It plays at the current volume.
`ACCEPT_DING=0` turns it off; `ACCEPT_DING_SOUND=/path/to/sound` picks another.

```bash
L=/opt/linux-voice-assistant
sudo cp -a $L/linux_voice_assistant ~/lva-backup
sudo $L/.venv/bin/python patch_bargein.py $L
sudo $L/.venv/bin/python patch_ding.py $L
sudo systemctl restart voice-satellite
```

## Also worth knowing
- `LVA_MAX_FOLLOWUPS` limits hands-free follow-ups (we use 1). Some installs ship it at 0, which silently disables
  "listen again" after a question.
- If your satellite logs Sendspin socket errors after upgrading, start LVA with `--enable-sendspin-bridge 0`.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
