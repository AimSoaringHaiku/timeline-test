import json,re,openpyxl,datetime,unicodedata,sys
def nz(s): return unicodedata.normalize('NFKC',s or '').replace('　','').replace(' ','')
def pdate(v):
    if isinstance(v,(datetime.datetime,datetime.date)): return v.strftime('%Y-%m-%d')
    if isinstance(v,(int,float)): return (datetime.date(1899,12,30)+datetime.timedelta(days=int(v))).isoformat()
    s=nz(str(v))
    m=re.match(r'(\d{4})\.(\d+)\.(\d+)$',s)
    if m: return '%04d-%02d-%02d'%tuple(map(int,m.groups()))
    m=re.match(r'R(\d+)\.(\d+)\.(\d+)$',s)
    if m: a,b,c=map(int,m.groups()); return '%04d-%02d-%02d'%(2018+a,b,c)
    if re.fullmatch(r'\d{5}',s): return pdate(int(s))
    return None
def stem(n):
    n=nz(n).split('\n')[0]
    n=re.split(r'[\d(（]',n)[0]
    n=re.sub(r'(錠|カプセル|顆粒|点眼液|点鼻液|外用液|内用液|シロップ|OD錠|粒状錠|注|点滴静注|静注|皮下注|硝子体内注射液|キット|配合錠|分散錠|懸濁性点眼液|経腸用液).*$','',n)
    return n
rows=[]
for f in ('000277966','000281578'):
    wb=openpyxl.load_workbook('pmda/%s.xlsx'%f,data_only=True)
    for ws in wb:
        for r in ws.iter_rows(min_row=4,values_only=True):
            if r[1] is None or r[3] is None: continue
            d=pdate(r[1])
            if not d: continue
            names=[x for x in str(r[3]).split('\n')]
            kb=nz(str(r[4])).replace('\n','/')
            rows.append((d,names[0],kb,str(r[5]).replace('\n',' ')))
data=json.load(open('f9/shin2.json'))
out=[]
for d in data:
    nm=d[3]; st=stem(nm)
    c=[x for x in rows if st and nz(x[1]).startswith(st) and x[0]<=d[1]]
    c.sort(key=lambda x:x[0])
    kinds=[(x[0],x[2]) for x in c]
    out.append((nm,d[1],st,kinds))
miss=[o for o in out if not o[3]]
print('matched',len(out)-len(miss),'of',len(out))
for o in out[:25]: print(o[0],'|',o[1],'|',o[3][-2:])
print('MISS',[ (o[0],o[2]) for o in miss])
json.dump(out,open('pmda/match.json','w'),ensure_ascii=False)
