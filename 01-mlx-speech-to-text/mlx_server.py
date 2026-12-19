#!/usr/bin/env python3
"""Jarvis speech-to-text on the Mac's GPU: MLX Whisper large-v3-turbo behind the Wyoming protocol (same as port 10300 today).
Built 17/12/2026 - about twice as fast as faster-whisper here (0.9 s vs 1.7 s per phrase, same accuracy).
Silence guard instead of faster-whisper's --vad-filter: the vocabulary prompt makes Whisper 'hear' prompt words in silence,
so near-silent audio returns "" and segments Whisper itself rates as no-speech are dropped.
usage: python mlx_server.py --port 10300"""
import argparse, asyncio, concurrent.futures, logging, os, sys, time
from functools import partial
import numpy as np
import mlx_whisper
from faster_whisper.vad import VadOptions, get_speech_timestamps   # same Silero speech detector as --vad-filter
from wyoming.asr import Transcribe, Transcript
from wyoming.audio import AudioChunk, AudioChunkConverter, AudioStart, AudioStop
from wyoming.info import AsrModel, AsrProgram, Attribution, Describe, Info
from wyoming.server import AsyncEventHandler, AsyncServer

REPO = os.environ.get("MLX_REPO", "mlx-community/whisper-large-v3-turbo")
PROMPT_FILE = os.environ.get("PROMPT_FILE") or next((f for f in (os.path.expanduser("~/stt-mlx/initial-prompt.txt"),
                                                      "/opt/wyoming-whisper/initial-prompt.txt") if os.path.exists(f)), "")
MIN_RMS = float(os.environ.get("MIN_RMS", "0.006"))        # loudest 30 ms below this (~ -44 dBFS) = silence
NO_SPEECH = float(os.environ.get("NO_SPEECH", "0.6"))
try:
    PROMPT = open(PROMPT_FILE).read().strip() or None
except OSError:
    PROMPT = None
POOL = concurrent.futures.ThreadPoolExecutor(1)          # MLX on one thread, one request at a time
log = logging.getLogger("mlx-stt")


def transcribe(pcm: bytes, lang: str) -> str:
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768.0
    if a.size < 1600:
        return ""
    n = a.size // 480 * 480
    loud = float(np.sqrt((a[:n].reshape(-1, 480) ** 2).mean(axis=1)).max()) if n else 0.0
    if loud < MIN_RMS:
        log.info("silence (peak rms %.4f) -> ''", loud)
        return ""
    if not get_speech_timestamps(a, VadOptions()):
        log.info("no speech (noise, peak rms %.4f) -> ''", loud)
        return ""
    t = time.time()
    r = mlx_whisper.transcribe(a, path_or_hf_repo=REPO, language=lang or "en", initial_prompt=PROMPT,
                               condition_on_previous_text=False)
    text = " ".join(s["text"].strip() for s in r.get("segments", []) if s.get("no_speech_prob", 0) < NO_SPEECH).strip()
    log.info("%.2fs %.1fs audio rms %.3f -> %r", time.time() - t, a.size / 16000, loud, text)
    return text


class Handler(AsyncEventHandler):
    def __init__(self, info, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.info, self.buf, self.lang = info, bytearray(), "en"
        self.conv = AudioChunkConverter(rate=16000, width=2, channels=1)

    async def handle_event(self, event) -> bool:
        if Describe.is_type(event.type):
            await self.write_event(self.info.event())
            return True
        if Transcribe.is_type(event.type):
            self.lang = Transcribe.from_event(event).language or "en"
            return True
        if AudioStart.is_type(event.type):
            self.buf = bytearray()
            return True
        if AudioChunk.is_type(event.type):
            self.buf += self.conv.convert(AudioChunk.from_event(event)).audio
            return True
        if AudioStop.is_type(event.type):
            try:
                text = await asyncio.get_running_loop().run_in_executor(POOL, transcribe, bytes(self.buf), self.lang)
            except Exception:
                log.exception("transcribe failed")
                text = ""
            await self.write_event(Transcript(text=text).event())
            self.buf = bytearray()
            return False
        return True


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=10300)
    args = ap.parse_args()
    logging.basicConfig(level=logging.INFO, stream=sys.stderr, format="%(asctime)s %(message)s")
    att = Attribution(name="Apple MLX / OpenAI Whisper", url="https://github.com/ml-explore/mlx-examples")
    info = Info(asr=[AsrProgram(name="mlx-whisper", description="MLX Whisper large-v3-turbo (Mac GPU)", attribution=att,
                                installed=True, version="1.0",
                                models=[AsrModel(name="large-v3-turbo", description="whisper large-v3-turbo",
                                                 attribution=att, installed=True, languages=["en"], version="1.0")])])
    await asyncio.get_running_loop().run_in_executor(POOL, lambda: mlx_whisper.transcribe(np.zeros(16000, np.float32), path_or_hf_repo=REPO, language="en"))
    log.info("model loaded, listening on %s", args.port)
    await AsyncServer.from_uri("tcp://0.0.0.0:%d" % args.port).run(partial(Handler, info))

if __name__ == "__main__":
    asyncio.run(main())
