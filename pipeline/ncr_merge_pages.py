"""Merge the device-extracted NCR page text (and cloud OCR output) into data/pages/<doc_id>.jsonl.

python3 pipeline/ncr_merge_pages.py <staged _pages dir> <ocr_out dir>
OCR output layout: <ocr_out>/<file stem>/<k>.txt where k indexes the list in the device's _ocr/<stem>.pages.json;
that list is reconstructed here from the needs_ocr pages in page order.
"""
import json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ncr_manifest import ROWS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC, OCR = Path(sys.argv[1]), Path(sys.argv[2])
OUT = ROOT / "data" / "pages"; OUT.mkdir(exist_ok=True)
MIN = 40

def clean(t):
    t = re.sub(r"[ \t]{4,}", "   ", t)
    t = re.sub(r"\n\s*\n\s*\n+", "\n\n", t)
    return t.strip()

tot_ocr = tot_missing = 0
for (doc_id, f, *_rest) in ROWS:
    stem = f[:-4]
    src = SRC / f"{stem}.jsonl"
    if not src.exists():
        print("MISSING", stem); continue
    rows = [json.loads(l) for l in open(src, encoding="utf-8")]
    need = [r for r in rows if r.get("src") == "needs_ocr"]
    od = OCR / stem
    for k, r in enumerate(need, 1):
        t = od / f"{k}.txt"
        if t.exists():
            txt = clean(t.read_text(encoding="utf-8"))
            if len(re.sub(r"\s", "", txt)) >= MIN:
                r["text"], r["src"] = txt, "ocr"; tot_ocr += 1
            else:
                r["text"], r["src"] = txt, "empty"
        else:
            r["src"] = "unread"; tot_missing += 1
    with open(OUT / f"{doc_id}.jsonl", "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps({"page": r["page"], "text": r["text"], "src": r["src"]}, ensure_ascii=False) + "\n")
print("docs", len(ROWS), "ocr pages merged", tot_ocr, "pages still unread", tot_missing)
