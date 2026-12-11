import re,subprocess,sys,json,urllib.request,os
pages={620:'64494',624:'65606',648:'71462',649:'72294',650:'73124',652:'74385',654:'75269',659:'76602',661:'77203',664:'77923'}
out={}
for n,pid in pages.items():
    h=subprocess.run(['curl','-sS','-L','-m','60',f'https://www.mhlw.go.jp/stf/newpage_{pid}.html'],capture_output=True).stdout.decode('utf-8','replace')
    links=re.findall(r'href="(/content/[0-9]+/[0-9]+\.pdf)"[^>]*>([^<]*)',h)
    # fallback: capture text of anchors
    res={'shin':None,'rule14':None}
    for href,txt in links:
        t=re.sub(r'\s+','',txt)
        if '新規薬価収載' in t and res['shin'] is None and '例外' not in t: res['shin']=href
        if '１４日ルール' in t and res['rule14'] is None: res['rule14']=href
    out[n]=res
    print(n,pid,res,flush=True)
json.dump(out,open('f9/links.json','w'))
