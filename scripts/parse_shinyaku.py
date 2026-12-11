import re,json,subprocess,unicodedata,csv
links=json.load(open('f9/links.json'))
KUBUN=['新有効成分含有医薬品','新医療用配合剤','新投与経路医薬品','新効能医薬品','新用量医薬品','剤形追加','新剤型医薬品','その他']
def norm(k):
    k=k.replace(' ','')
    out=[]
    for key,full in [('新有効成分','新有効成分含有医薬品'),('新医療用配合','新医療用配合剤'),('新投与経路','新投与経路医薬品'),('新効能','新効能医薬品'),('新用量','新用量医薬品'),('剤形追加','剤形追加'),('剤型追加','剤形追加')]:
        if key in k and full not in out: out.append(full)
    return '、'.join(out) if out else k
rows=[]
for n,res in links.items():
    b=res['shin'].split('/')[-1][:-4]
    t=unicodedata.normalize('NFKC',subprocess.run(['pdftotext','-layout',f'f9/{b}.pdf','-'],capture_output=True).stdout.decode('utf-8','replace'))
    m=re.search(r'新医薬品一覧表[（(]令和\s*(\d+)\s*年\s*(\d+)\s*月\s*(\d+)\s*日収載予定',t)
    date=f'{2018+int(m.group(1))}-{int(m.group(2)):02d}-{int(m.group(3)):02d}'
    exp=1; cnt=0
    for line in t.split('\n'):
        mm=re.match(r'^\s*(\d{1,2})\s{1,3}(\S.*)$',line)
        if not mm or int(mm.group(1))!=exp: continue
        cols=re.split(r'\s{2,}',mm.group(2).strip())
        if len(cols)<4: continue
        name=cols[0]
        # find 区分 in the whole rest of line
        rest=mm.group(2)
        km=re.search(r'(新有効成分[^\s]*|新医療用配合[^\s]*|新投与経路[^\s]*|新効能[^\s]*|新用量[^\s]*)',rest)
        kubun=norm(rest[km.start():km.start()+40].split('円')[0]) if km else ''
        rows.append([int(n),date,exp,name,cols[2] if len(cols)>2 else '',kubun])
        exp+=1; cnt+=1
    print(n,date,cnt)
json.dump(rows,open('f9/shin2.json','w'),ensure_ascii=False)
