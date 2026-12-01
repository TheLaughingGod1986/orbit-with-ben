import json, subprocess, sys, numpy as np
from faster_whisper import WhisperModel
wav, wj = sys.argv[1], sys.argv[2]
pcm = subprocess.run(["ffmpeg","-v","error","-i",wav,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True,check=True).stdout
a = np.frombuffer(pcm, np.int16).astype(np.float32)/32768
m = WhisperModel("small.en", device="cpu", compute_type="int8")
segs,_ = m.transcribe(a, word_timestamps=True, beam_size=5)
ww = [w for s in segs for w in s.words]
norm = lambda t: "".join(c for c in t.lower() if c.isalnum())
J = json.load(open(wj))["words"]
a1 = [norm(w.word) for w in ww]; a2 = [norm(w["text"]) for w in J]
print("whisper:", " ".join(a1)); print("words.json:", " ".join(a2))
print("text_match:", a1 == a2, len(a1), len(a2))
if a1 == a2:
    d = [abs(w.end - j["end"]) for w, j in zip(ww, J)]
    print("max_end_diff_s: %.3f mean: %.3f" % (max(d), sum(d)/len(d)))
    for w, j in list(zip(ww, J))[:4]: print(j["text"], "json_end", j["end"], "whisper_end", round(w.end,2))
