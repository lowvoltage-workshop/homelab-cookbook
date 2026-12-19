"""BARGE-IN (18/12/2026): 'Hey Jarvis' while Jarvis is TALKING cuts the reply and starts a new request.
The wake word keeps listening during a reply (still paused while the mic streams a command). Off with BARGE_IN=0.
Idempotent. usage: python3 patch_bargein.py <lva repo dir>"""
import os, sys
D = os.path.join(sys.argv[1], "linux_voice_assistant")


def patch(rel, pairs):
    p = os.path.join(D, rel); s = open(p, encoding="utf-8").read()
    if "BARGE-IN" in s:
        print(rel, "already"); return
    for a, b in pairs:
        assert s.count(a) == 1, (rel, s.count(a), a[:70])
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8").write(s); print(rel, "ok")


patch("__main__.py", [(
    "wake_word_running = gate_wake_words(wake_words, oww_features, satellite is None or satellite.pipeline.active, wake_word_running)",
    "wake_word_running = gate_wake_words(wake_words, oww_features, satellite is None or (satellite.pipeline.active and not "
    "_barge_in_window(state)), wake_word_running)  # BARGE-IN")])

p = os.path.join(D, "__main__.py"); s = open(p, encoding="utf-8").read()
if "def _barge_in_window" not in s:
    s += '''

def _barge_in_window(state) -> bool:
    """BARGE-IN: True while a reply is playing, so the wake word may interrupt it (BARGE_IN=0 turns this off)."""
    if os.environ.get("BARGE_IN", "1") == "0":
        return False
    try:
        return bool(state.tts_player.is_playing)
    except Exception:  # pylint: disable=broad-except
        return False
'''
    if "\nimport os\n" not in s:
        s = "import os\n" + s if not s.startswith("#!") else s.replace("\n", "\nimport os\n", 1)
    open(p, "w", encoding="utf-8").write(s)

OLD = """        if self._pipeline_active:
            _LOGGER.debug("Ignoring wake word - pipeline already active")
            return
"""
NEW = """        if self._pipeline_active:
            # BARGE-IN (18/12/2026): 'Hey Jarvis' over a reply cuts it off and starts again
            try:
                talking = bool(self.state.tts_player.is_playing)
            except Exception:  # pylint: disable=broad-except
                talking = False
            if talking and __import__("os").environ.get("BARGE_IN", "1") != "0" and not getattr(self, "_barging", False):
                _LOGGER.info("BARGE-IN: wake word during the reply - stopping it and listening again")
                self._barging = True
                self.stop_listening()

                def _again() -> None:
                    self._barging = False
                    if not self._pipeline_active:
                        self.wakeup(wake_word, detection)
                    else:
                        _LOGGER.info("BARGE-IN: still busy after stopping the reply - say Hey Jarvis again")
                threading.Timer(0.6, _again).start()
                return
            _LOGGER.debug("Ignoring wake word - pipeline already active")
            return
"""
for f in ("pipeline/standard.py", "pipeline/wake_word_verification.py"):
    patch(f, [(OLD, NEW)])
