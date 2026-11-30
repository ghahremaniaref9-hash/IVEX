import json, subprocess, sys, time
import numpy as np
from faster_whisper import WhisperModel
src, out = sys.argv[1], sys.argv[2]
t0 = time.time()
model = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=4)
print("model hazır", round(time.time() - t0), "sn", flush=True)
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
audio = np.frombuffer(raw, np.float32)
segs, info = model.transcribe(audio, language="tr", beam_size=8, word_timestamps=True, vad_filter=True, initial_prompt="IVEX Medya. Instagram sayfası, reklam, hedef kitle, potansiyel müşteri, içerik stratejisi, hedef odaklı reklamlar, takipçi, satış.",
                              condition_on_previous_text=False)
data = []
for s in segs:
    data.append({"start": s.start, "end": s.end, "text": s.text.strip(),
                 "words": [{"start": w.start, "end": w.end, "word": w.word, "p": w.probability} for w in s.words]})
    print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}", flush=True)
json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("bitti", round(time.time() - t0), "sn", flush=True)
