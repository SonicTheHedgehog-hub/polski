"""Baut reads.json (Lese-Bibliothek) aus tools/reads_stories.py und tools/reads_gloss.py."""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from reads_stories import STORIES
from reads_gloss import G
from reads_gloss2 import G2, OVERRIDE
W = r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]+"
gloss = {}
for src, ov in ((G, set()), (G2, OVERRIDE)):
    seen = set()
    for ln in src.strip().split("\n"):
        f, rest = ln.split("=", 1); p = rest.split("|")
        assert len(p) in (3, 4) and f not in seen and (f not in gloss or f in ov), ln
        seen.add(f); gloss[f] = p if len(p) == 4 else p + [""]
out, miss = [], set()
for s in STORIES:
    lines = []
    for ln in s["text"].strip().split("\n"):
        pl, de = [x.strip() for x in ln.split(" | ")]
        if pl.startswith("## "): lines.append([pl[3:], de[3:] if de.startswith("## ") else de, 1]); continue
        for w in re.findall(W, pl):
            if w.lower() not in gloss: miss.add(w.lower())
        lines.append([pl, de])
    out.append({"id": s["id"], "level": s["level"], "title": s["title"], "de": s["de"], "part": s.get("part", ""), "lines": lines,
                "quiz": [{"q": q, "qde": qd, "o": o, "a": a} for q, qd, o, a in s["quiz"]]})
assert not miss, sorted(miss)
unused = set(gloss) - {w.lower() for s in out for l in s["lines"] if len(l) == 2 for w in re.findall(W, l[0])}
json.dump({"stories": out, "gloss": gloss}, open("reads.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "Geschichten,", sum(1 for s in out for l in s["lines"] if len(l) == 2), "Sätze,", len(gloss), "Wortformen", ("· unbenutzt: " + " ".join(sorted(unused))) if unused else "")
