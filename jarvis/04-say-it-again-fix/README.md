<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# 04 - The "could you say it again?" dead end

## The symptom
You say "bedroom off". It's misheard ("bad dream off"), goes to the LLM, and the LLM says *"I didn't catch that - could
you say it again?"* The satellite keeps listening, you say "bedroom off" again, perfectly... and it **still** fails.
"Prefer handling commands locally" is on, and the same sentence works fine on a fresh "Hey Jarvis".

## Why
When the LLM's reply **ends with a question mark**, Home Assistant marks the conversation to *continue with that
agent*. On the follow-up turn the pipeline runs in **agent-only mode** - it skips sentence triggers and local intents
entirely and hands your words straight to the LLM. (In Home Assistant's `assist_pipeline/default_pipeline.py`:
`continue_conversation_agent` sets `_intent_agent_only = True`, and both the sentence-trigger and the
`prefer_local_intents` steps are wrapped in `if not self._intent_agent_only`.) A small local LLM that has no control
of the house then can't do the command either - so you get "didn't catch that" again, forever.

You can confirm it in **Settings > Voice assistants > (pipeline) > Debug**: the failed retry shows
`processed_locally: false` and the same `conversation_id` as the turn before.

## The fix
1. **Make the LLM's "didn't catch that" line end with a full stop**, e.g.
   *"I'm afraid I didn't catch that command, sir - say it again."* Now Home Assistant does *not* lock the next turn.
2. **Let the satellite re-listen by itself.** [patch_relisten.py](patch_relisten.py) patches Linux Voice Assistant:
   when the reply text contains "didn't catch that", it starts its own follow-up. That follow-up is a fresh run, so
   local commands are tried first.

```bash
sudo /opt/linux-voice-assistant/.venv/bin/python patch_relisten.py /opt/linux-voice-assistant
sudo systemctl restart voice-satellite      # or however your LVA runs
```
The follow-up count is still capped by `LVA_MAX_FOLLOWUPS` (we use 1), so a noisy room can't keep the mic open.

**Rule of thumb:** never end an LLM reply with "?" just to make the speaker listen again.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
