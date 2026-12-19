<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# 06 - Long-term memory for a local assistant

## Where it lives
Home Assistant's Ollama integration talks to a small **proxy** in front of Ollama (it adds web search, household facts
and memory to the request, then passes it on). The memory is a plain text file - one dated line per fact - that you can
read and edit yourself:
```
14/12/2026: the spare key is with Mary next door
17/12/2026: (noticed) the dentist appointment is next Tuesday 22/12/2026 at 10
```
"Jarvis, remember ...", "what do you remember?" and "forget that" are handled in the proxy without calling the LLM.

## Upgrade 1 - recall by meaning
Word matching found "spare key" only if you said "spare key". Now each memory line is turned into an embedding with
Ollama's **`nomic-embed-text`** (~274 MB, runs locally), cached next to the file, and the question is compared by cosine
similarity (threshold 0.62). In tests:

| Question | Found |
|---|---|
| who has the key to the house? | the spare key is with Mary next door |
| when does the rubbish get collected? | the bins go out on Thursday night |
| when is the heating engineer coming? | the boiler service is booked for the 9th of January |
| what's the weather like tomorrow? | *(nothing - correctly)* |

The matching lines are added to the LLM's context as "things the user told you to remember".

## Upgrade 2 - noticing facts
If you *tell* Jarvis something worth keeping, he saves it without being asked. After each request, a background thread
waits 20 s (so the reply is never slowed), skips questions, commands and anything under five words, and asks the LLM
for JSON: `{"fact": "..."}` or `{"fact": ""}`. Near-duplicates (similarity >= 0.9) are skipped. Saved lines are marked
"(noticed)" so you can see and remove them.

**Dates are done in code, not by the model.** The 8B model reliably got "on Saturday" wrong. [fixdates2.py](fixdates2.py)
turns weekdays and "tomorrow" into real dates with a few lines of Python after the model has answered.

## "Remember" vs the calendar
If you also have a natural-language "add to my calendar" feature, make sure **"remember ..." goes to memory** and only
"remember **to** ..." becomes a to-do. Ours turned "remember my birthday on the 8th of March" into a calendar event.

## The code
[patch_memory2.py](patch_memory2.py) is the patch we applied to our proxy - it shows the functions (`_embed`, `_cos`,
`memory_semantic`, `notice_fact`) and where they hook in. Your proxy will differ; treat it as a worked example.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
