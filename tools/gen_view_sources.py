#!/usr/bin/env python3
"""確認用ビューのS番号(SNO)と最終確認日(CHK)を、registry写しのCSVから生成する。
使い方: python3 -I tools/gen_view_sources.py <sources_registry_<commit>.csv>"""
import csv, json, re, sys
from pathlib import Path

view = Path(__file__).resolve().parent.parent / "drafts" / "timeline_view.html"
src = Path(sys.argv[1])
rows = [{k.strip(): (v or "").strip() for k, v in r.items()}
        for r in csv.DictReader(src.open(encoding="utf-8-sig"))]
reg = {}
for r in rows:
    h = r["SHA-256"][:8].lower()
    if re.fullmatch(r"[0-9a-f]{8}", h):
        assert h not in reg, "SHA8が重複: " + h
        reg[h] = r

s = view.read_text(encoding="utf-8")
block = re.search(r"^const SRC=\{.*?^function src", s, re.S | re.M).group(0)
keys = sorted(set(re.findall(r'\["([0-9a-f]{8})"', block)))
sno = {k: reg[k]["S番号"] for k in keys if k in reg}
chk = {k: reg[k]["最終確認日"] for k in keys if k in reg and reg[k]["最終確認日"]}
dump = lambda d: json.dumps(d, ensure_ascii=False, separators=(",", ":"))
s, a = re.subn(r"^const SNO=.*$", lambda m: "const SNO=" + dump(sno) + ";", s, flags=re.M)
note = "// SNOとCHKは tools/gen_view_sources.py が生成する(手で直さない)。元: "
s, b = re.subn(r"^//[^\n]*\nconst CHK=.*$", lambda m: note + src.name.split("-blob-")[0] + "\nconst CHK=" + dump(chk) + ";", s, flags=re.M)
assert (a, b) == (1, 1), (a, b)
view.write_text(s, encoding="utf-8")
print("keys", len(keys), "numbered", len(sno), "checked", len(chk), "unnumbered", [k for k in keys if k not in reg])
for k in keys:
    print(k, sno.get(k, "未採番"), chk.get(k, "未確認"))
