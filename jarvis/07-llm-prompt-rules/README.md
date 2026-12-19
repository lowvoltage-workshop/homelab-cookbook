<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# 07 - Prompt rules for a small local LLM

Our setup: Home Assistant matches commands locally first; only what doesn't match reaches the LLM (`qwen3:8b` via
Ollama), and the LLM has **no** control of the house. These rules made it behave.

## 1. It must never pretend
When a command reached the LLM (usually because it was misheard), it cheerfully replied *"I shall set the volume,
sir"* - and nothing happened. Rule:
```
You CANNOT control anything in the house. If the message is a command (turn, set, play, stop, volume...),
do not say you have done it. Instead say exactly:
I'm afraid I didn't catch that command, sir - say it again.
```

## 2. Don't end replies with a question mark
A "?" at the end makes Home Assistant continue the conversation with the LLM only - your next words skip every local
command. See [recipe 04](../04-say-it-again-fix/).
```
NEVER end a reply with a question or a question mark.
```

## 3. Ignore fragments and the TV
Speech recognition sometimes sends half a sentence or a line from the television.
```
Questions and commands are ALWAYS answered normally. ONLY when the message is neither - a meaningless fragment such
as 'I feel' or 'Close to', or overheard chatter - reply with exactly: Sorry, sir, I didn't catch that - say it again.
Never reply with only 'Yes, sir'.
```

## 4. Spoken, not written
Short answers, no lists or markdown, numbers and units written to be read aloud (British units in our case:
miles, mph, Celsius).

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
