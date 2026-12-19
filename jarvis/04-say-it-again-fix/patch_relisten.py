"""RELISTEN (18/12/2026): after Jarvis's "didn't catch that command" line the satellite listens again ITSELF.
Home Assistant locks a follow-up to the AI when the AI asks for it (skipping room commands), so the AI line no
longer asks; the satellite forces the follow-up instead and HA tries local commands first. Idempotent.
usage: python3 patch_relisten.py <lva repo dir>"""
import os, sys
D = os.path.join(sys.argv[1], "linux_voice_assistant", "pipeline")
OLD = '            tts_text = data.get("text", "").strip()\n'
NEW = OLD + ('            if __import__("re").search(r"didn.?t catch that", tts_text, __import__("re").I):  # RELISTEN\n'
             '                self._continue_conversation = True\n')
for f in ("standard.py", "wake_word_verification.py"):
    p = os.path.join(D, f); s = open(p, encoding="utf-8").read()
    if "RELISTEN" in s:
        print(f, "already"); continue
    assert s.count(OLD) == 1, (f, s.count(OLD))
    open(p, "w", encoding="utf-8").write(s.replace(OLD, NEW)); print(f, "ok")
