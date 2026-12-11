import sys, json, soundfile as sf
from kokoro_onnx import Kokoro

LINES = [
    "Every delivery programme has the same dream. Agents. Speed. Lower cost.",
    "And the car is fast. But look around. Who designed it? Who set the strategy? Who is in the pit?",
    "Most integration work is routine. Source, target, pattern. But a few decisions need real judgement. At this speed, they get buried.",
    "So ask the question nobody is asking. When it is built, who runs it? And who answers for it? "
    "One person at a switchboard, watching the lights? Or a few people, stamping what they never shaped?",
    "Then one day, a flow fails. The machine can tell you what it does. Nobody can tell you why. Because nobody decided.",
    "The question is not how fast you go. It is where control sits. Control is designed in from the start. Not reviewed in at the end.",
]

k = Kokoro("/home/claude/tts/kokoro-v1.0.int8.onnx", "/home/claude/tts/voices-v1.0.bin")
durs = []
for i, line in enumerate(LINES):
    samples, sr = k.create(line, voice="bm_george", speed=0.95, lang="en-gb")
    sf.write(f"vo{i}.wav", samples, sr)
    durs.append(len(samples) / sr)
json.dump(durs, open("vo_durs.json", "w"))
print([round(d, 2) for d in durs], sr)
