"""f9/links.json に載っている中医協総会資料（新医薬品一覧表）のPDFを f9/ に保存する。
使い方: mkdir -p f9 && python3 scripts/shinyaku_links.py && python3 scripts/fetch_pdfs.py
"""
import json, os, subprocess
links = json.load(open('f9/links.json'))
for n, res in links.items():
    for key in ('shin', 'rule14'):
        href = res.get(key)
        if not href:
            continue
        out = os.path.join('f9', href.split('/')[-1])
        if not os.path.exists(out):
            subprocess.run(['curl', '-sS', '-L', '-m', '120', '-o', out, 'https://www.mhlw.go.jp' + href], check=True)
        print(n, key, out)
