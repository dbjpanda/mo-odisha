"""Neural voice for tts_say.py:  tts_say.py --cmd 'python3 tts_kokoro.py {txt} {out}'
Env: KOKORO_DIR (holds kokoro-v1.0.onnx, voices-v1.0.bin), KOKORO_VOICE, KOKORO_SPEED."""
import os, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

d = os.environ.get("KOKORO_DIR", ".")
tts = Kokoro(f"{d}/kokoro-v1.0.onnx", f"{d}/voices-v1.0.bin")
voice = os.environ.get("KOKORO_VOICE", "af_heart")
speed = float(os.environ.get("KOKORO_SPEED", "1.0"))
out, sr = [], 24000
for line in filter(None, (l.strip() for l in open(sys.argv[1]).read().split("\n"))):
    wav, sr = tts.create(line, voice=voice, speed=speed, lang="en-gb" if voice.startswith("b") else "en-us")
    out += [wav, np.zeros(int(sr * 0.7), np.float32)]  # pause so split_takes can cut between lines
sf.write(sys.argv[2], np.concatenate(out), sr)
