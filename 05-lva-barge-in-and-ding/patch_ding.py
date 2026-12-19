"""ACCEPT-DING (18/12/2026): a small ding as soon as Home Assistant accepts 'Hey Jarvis' (second-check mode has
no wake sound). Plays sounds/wake_word_triggered.flac at the satellite's current volume (never louder).
ACCEPT_DING=0 turns it off; ACCEPT_DING_SOUND=<path> picks another sound. Idempotent. usage: python3 x.py <lva dir>"""
import os, sys
p = os.path.join(sys.argv[1], "linux_voice_assistant", "pipeline", "wake_word_verification.py")
s = open(p, encoding="utf-8").read()
if "ACCEPT-DING" in s:
    print("already"); sys.exit()
a = """            if self._stop_waiting_for_verdict("accepted"):
                # As on the Voice PE, media is ducked once the wake word is accepted, not on the detection
                self.duck()
"""
b = a + """                # ACCEPT-DING (18/12/2026): tell the user they were heard
                _env = __import__("os").environ
                if _env.get("ACCEPT_DING", "1") != "0":
                    _ding = _env.get("ACCEPT_DING_SOUND") or __import__("os").path.join(
                        __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))),
                        "sounds", "wake_word_triggered.flac")
                    if __import__("os").path.exists(_ding):
                        try:
                            self.state.tts_player.play(_ding)
                        except Exception as _e:  # pylint: disable=broad-except
                            _LOGGER.warning("ACCEPT-DING failed: %s", _e)
"""
assert s.count(a) == 1, s.count(a)
open(p, "w", encoding="utf-8").write(s.replace(a, b)); print("ok")
