import json, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter

D=lambda s: dt.date.fromisoformat(s)
links=json.load(open('f9/links.json'))
shin=json.load(open('f9/shin2.json',encoding='utf-8'))
meetings={620:'2025-10-15',624:'2025-11-05',648:'2026-03-11',649:'2026-04-08',650:'2026-05-13',652:'2026-07-08',654:'2026-08-05',659:'2026-10-07',661:'2026-11-06',664:'2026-12-09'}
rule_names={'ビルベイ顆粒200μg':'30日(例外案)','ボラニゴ錠10mg':'30日(例外案)','マルシロン配合錠':'20日(例外案)','ビクレンボ配合錠':'制限なし(例外案)'}
unread={649,650}  # exception docs could not be read as text

CH='https://www.mhlw.go.jp/stf/shingi/shingi-chuo_128154.html'
KT='https://www.mhlw.go.jp/stf/newpage_67729.html'
KOKU='https://www.mhlw.go.jp/content/12400000/001665291.pdf'
R14='https://www.mhlw.go.jp/content/10808000/001777780.pdf'
SAWAI='沢井製薬「2026年度調剤報酬改定の要点整理」(PDF、利用者提供)'
SOUKAI_LIST='総会一覧（開催日・議題の記載）'

def shin_url(n): return 'https://www.mhlw.go.jp'+links[str(n)]['shin']

# ---- 収載ごとの集計
by_n={}
for n,date,no,name,co,kubun in shin:
    by_n.setdefault(n,{'date':date,'items':[]})['items'].append((name,kubun))

def first_of_next_month(d):
    y,m=d.year,d.month+1
    if m==13: y,m=y+1,1
    return dt.date(y,m,1)
def release_date(d):
    s=first_of_next_month(d); return dt.date(s.year+1,s.month,1)

TODAY='2026-12-09'
ev=[]  # (date, kubun, ryoiki, event, memo, v1, v2, v3, source, got)
def add(date,kubun,ryoiki,event,memo,v1,v2,v3,src,got=TODAY): ev.append((D(date),kubun,ryoiki,event,memo,v1,v2,v3,src,D(got)))

# 改定サイクル
add('2025-10-17','中医協','調剤報酬','中医協総会（第621回）。個別事項（その1）で、後発医薬品・バイオ後続品の使用体制、服用薬剤調整支援等の評価を議論','2026年度改定の論点出しの時期','一次確認済',SOUKAI_LIST,'',CH)
add('2025-11-28','中医協','調剤報酬','中医協総会（第631回）。「調剤について（その2）」','調剤分野の論点を扱った回','一次確認済',SOUKAI_LIST,'',CH)
add('2025-12-09','基本方針・大臣折衝','制度全般','令和8年度診療報酬改定の基本方針（社会保障審議会 医療保険部会・医療部会）','','一次確認済','厚労省の改定ページ','',KT)
add('2025-12-10','中医協','制度全般','中医協総会（第634回）。基本的な見解（各号意見）','','一次確認済',SOUKAI_LIST,'',CH)
add('2025-12-12','中医協','制度全般','中医協総会（第635回）。基本方針、公益委員案の提示','','一次確認済',SOUKAI_LIST,'',CH)
add('2025-12-24','基本方針・大臣折衝','制度全般','大臣折衝事項（令和8年度診療報酬改定について）','内容は未読','一次確認済','厚労省の改定ページ','',KT)
add('2025-12-26','中医協','制度全般','中医協総会（第639回）。改定率等、薬価・材料・費用対効果の制度改革の骨子（案）、各号意見','','一次確認済',SOUKAI_LIST,'',CH)
add('2026-01-14','諮問・答申','制度全般','厚労大臣が中医協に諮問（第641回。「これまでの議論の整理（案）」も議題）','答申まで30日','一次確認済','厚労省の改定ページ','',KT)
add('2026-01-21','中医協','制度全般','中医協総会（第643回）。意見発表者による意見発表','','一次確認済',SOUKAI_LIST,'',CH)
add('2026-01-23','中医協','制度全般','中医協総会（第644〜646回、1/30まで）。個別改定項目（その1〜3）、答申書の附帯意見案、パブリックコメント・公聴会の報告','個別の点数と算定要件が固まっていく時期','一次確認済',SOUKAI_LIST,'',CH)
add('2026-02-13','諮問・答申','制度全般','中医協が厚労大臣に答申（決定）。個別改定項目を公表。薬価・材料関連の通知も同日付','決定から告示・通知まで20日','一次確認済','厚労省の改定ページ、総会一覧（第647回）','',KT)
add('2026-03-05','告示・通知','調剤報酬','告示第69号（診療報酬の算定方法の一部を改正する件）、保医発0305第6号（実施上の留意事項。調剤点数表を含む）、第7号・第8号（施設基準）などを発出','適用開始まで88日。官報掲載日は未確認','一次確認済','告示、通知','',KT)
add('2026-03-23','疑義解釈・事務連絡','調剤報酬','疑義解釈資料（その1）。以後、その15（2026-11-30）まで続く','適用の2か月以上前から出始め、適用後も約8か月続いた','一次確認済','事務連絡','',KT)
add('2026-04-20','疑義解釈・事務連絡','調剤報酬','施設基準の届出チェックリストを送付（薬局用あり）','届出の準備が必要な時期','一次確認済','事務連絡','',KT)
add('2026-04-24','疑義解釈・事務連絡','調剤報酬','ベースアップ評価料の施設基準の届出について周知','','一次確認済','事務連絡','',KT)
add('2026-06-01','適用開始','調剤報酬','改定の適用開始（告示第69号の制定文に「令和八年六月一日から適用する」とある）','点数・算定要件が改定後のものに切り替わる日','一次確認済','告示','',KOKU)
add('2026-07-22','検証・報告','調剤報酬','中医協総会（第653回）。「主な施設基準の届出状況等について」','','一次確認済',SOUKAI_LIST,'',CH)
add('2026-09-10','疑義解釈・事務連絡','調剤報酬','経過措置を設けた施設基準の取扱いについて（事務連絡）','','一次確認済','事務連絡','',KT)
add('2026-11-11','検証・報告','制度全般','中医協総会（第662回）。診療報酬改定結果検証部会からの報告','','一次確認済',SOUKAI_LIST,'',CH)
add('2026-11-30','疑義解釈・事務連絡','調剤報酬','疑義解釈資料（その15）。掲載されている最新','','一次確認済','事務連絡','',KT)
add('2026-12-02','検証・報告','制度全般','中医協総会（第663回）。費用対効果評価、入院・外来医療等の調査・評価分科会からの報告','','一次確認済',SOUKAI_LIST,'',CH)
add('2026-12-04','疑義解釈・事務連絡','調剤報酬','経過措置を設けた施設基準の取扱いについて（事務連絡、令和8年12月4日付）','','一次確認済','事務連絡','',KT)
add('2026-12-09','中医協','制度全般','中医協総会（第664回）。新規薬価収載、DPC、「令和９年度の診療報酬の加減算の調整に対する見解（各号意見）」などが議題','議題の意味は未確認。議事録は未公開','一次確認済',SOUKAI_LIST,'保留','https://www.mhlw.go.jp/stf/newpage_77923.html')

# 薬価収載・14日制限解除
for n,info in sorted(by_n.items()):
    d=D(info['date']); items=info['items']
    names='、'.join(x[0] for x in items)
    fut = d>D(TODAY)
    add(info['date'],'薬価収載','新薬',f"新医薬品{len(items)}品目の薬価収載{'予定' if fut else ''}（中医協総会 {meetings[n]} で議題）",names+'。実際の収載日は告示で未照合','見通し' if fut else '一次確認済','総会資料（新医薬品一覧表）','',shin_url(n))
    rd=release_date(d)
    ex=[f"{nm}は{rule_names[nm]}" for nm,_ in items if nm in rule_names]
    memo='新有効成分含有医薬品などで、14日分までの処方日数の上限が外れる。'
    if info['date']=='2025-11-12': memo='例：ネクセトール錠180mg（利用者提示の2026-12-01と一致）。'+memo
    if ex: memo+=' 例外：'+'、'.join(ex)+'。'
    if n in unread: memo+=' 例外資料は文字が取れず未確認。'
    memo+=' 対象品目：'+names
    add(rd.isoformat(),'14日制限解除','新薬',f"{info['date']}収載の{len(items)}品目で、新医薬品の14日処方日数制限の期間が終わる（収載の翌月1日から1年）",memo,'未照合','中医協資料（総－3－2）のルール＋計算値','保留' if n in unread else '',R14)

# 報道・見通し
add('2026-11-20','報道・見通し','制度全般','財政審が令和9年度予算編成等に関する建議（秋の建議）をまとめた。見出しは「薬局の集約化や大規模化も含め取り組む必要」','','未照合','民間記事','','https://www.dgs-on-line.com/articles/3404','2026-12-08')
add('2026-11-27','報道・見通し','OTC・販売','規制改革推進会議。オンラインでの医薬品販売を「整備」、年内に検討開始（見出し）','','見通し','民間記事','','https://www.dgs-on-line.com/articles/3408','2026-12-08')
add('2026-11-30','報道・見通し','調剤報酬','電子処方箋管理システムへの調剤結果の登録を薬局開設者の遵守事項とする省令を公布（報道）','官報・厚労省で未照合','未照合','民間記事','','https://www.dgs-on-line.com/articles/3410','2026-12-08')
add('2026-12-02','報道・見通し','調剤報酬','「薬局・薬剤師の機能強化等に関する検討会」。薬剤師需給推計、地域連携薬局の「必要数」設定を議論（報道）','','未照合','民間記事','','https://www.dgs-on-line.com/articles/3412','2026-12-08')
add('2027-01-01','報道・見通し','OTC・税制','セルフメディケーション税制の対象品目が約7,400から約1万900製品に拡大（報道）。薬局製造販売医薬品、OTC検査薬も加わる','厚労省の対象品目リストで未照合','見通し','民間記事','','notes/selfmedication-tax-2027.md（利用者提供の記事文章）','2026-12-04')
add('2027-04-01','報道・見通し','調剤報酬','調剤結果登録の遵守事項の施行日（報道、令和9年4月1日）','官報で確認後に確定','見通し','民間記事','','https://www.dgs-on-line.com/articles/3410','2026-12-08')
add('2027-06-01','報道・見通し','調剤報酬','服用薬剤調整支援料2などの適用開始（沢井製薬PDFの記載）','通知で未照合','見通し','総説・二次資料','',SAWAI,'2026-12-08')
add('2031-01-01','報道・見通し','OTC・税制','痩身・美容目的で使われうる医薬品（例：防風通聖散）がセルフメディケーション税制の対象外に（報道）','','見通し','民間記事','','notes/selfmedication-tax-2027.md（利用者提供の記事文章）','2026-12-04')

ev.sort(key=lambda x:(x[0],x[1]))

# ---- workbook
FONT='Arial'
hdr_fill=PatternFill('solid',fgColor='1F3864'); hdr_font=Font(name=FONT,bold=True,color='FFFFFF',size=10)
base=Font(name=FONT,size=10)
wrap=Alignment(wrap_text=True,vertical='top')
thin=Side(style='thin',color='BFBFBF'); border=Border(top=thin,bottom=thin,left=thin,right=thin)

wb=Workbook()
ws=wb.active; ws.title='タイムライン'
heads=['日付','月','区分','領域','出来事','現場への影響・メモ','①検証状態','②根拠の種類','③補足フラグ','出典','取得日']
ws.append(heads)
for i,e in enumerate(ev,start=2):
    date,kubun,ry,event,memo,v1,v2,v3,src,got=e
    ws.append([date,f'=TEXT(A{i},"yyyy-mm")',kubun,ry,event,memo,v1,v2,v3,src,got])
n=len(ev)+1
widths=[12,9,17,11,62,52,12,24,11,44,12]
for c,w in enumerate(widths,1): ws.column_dimensions[get_column_letter(c)].width=w
for c in range(1,12):
    cell=ws.cell(1,c); cell.fill=hdr_fill; cell.font=hdr_font; cell.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True); cell.border=border
for r in range(2,n+1):
    for c in range(1,12):
        cell=ws.cell(r,c); cell.font=base; cell.alignment=wrap; cell.border=border
    ws.cell(r,1).number_format='yyyy-mm-dd'; ws.cell(r,11).number_format='yyyy-mm-dd'
ws.freeze_panes='C2'
ws.auto_filter.ref=f'A1:K{n}'
colors={'中医協':'DCE6F1','基本方針・大臣折衝':'DCE6F1','諮問・答申':'9DC3E6','告示・通知':'E2EFDA','適用開始':'A9D08E','疑義解釈・事務連絡':'EDF5E8','薬価収載':'FCE4D6','14日制限解除':'F4B183','報道・見通し':'FFF2CC','検証・報告':'E4DFEC'}
for k,col in colors.items():
    ws.conditional_formatting.add(f'C2:C{n+200}',FormulaRule(formula=[f'$C2="{k}"'],fill=PatternFill('solid',bgColor=col,fgColor=col),stopIfTrue=False))
ws.conditional_formatting.add(f'A2:B{n+200}',FormulaRule(formula=['AND($A2<>"",$A2>=TODAY())'],fill=PatternFill('solid',bgColor='FFE699',fgColor='FFE699')))
ws.conditional_formatting.add(f'A2:B{n+200}',FormulaRule(formula=['AND($A2<>"",MOD(VALUE(RIGHT($B2,2)),2)=0)'],fill=PatternFill('solid',bgColor='EDEDED',fgColor='EDEDED')))
ws.row_dimensions[1].height=26

# ---- 新薬
w2=wb.create_sheet('新薬_収載と制限解除')
h2=['収載予定日','銘柄名','承認区分','制限開始日','制限解除日','14日ルールの対象（目安）','14日ルールの例外（案）','発売日（企業発表）','①検証状態','②根拠の種類','③補足フラグ','出典（総会資料）','備考']
w2.append(h2)
r=2
for n_,date,no,name,co,kubun in shin:
    fut=D(date)>D(TODAY)
    ex=rule_names.get(name,'')
    note=''
    if n_ in unread: note='この回の14日ルール例外の資料は文字が取れず未確認。'
    if fut: note+='収載予定日（総会で議題）。実際の収載は告示で確認する。'
    w2.append([D(date),name,kubun,f'=DATE(YEAR(A{r}),MONTH(A{r})+1,1)',f'=EDATE(D{r},12)',
        f'=IF(OR(ISNUMBER(SEARCH("新有効成分",C{r})),ISNUMBER(SEARCH("新医療用配合",C{r})),ISNUMBER(SEARCH("新投与経路",C{r}))),"対象（目安）","要確認")',
        ex,'未調査','見通し' if fut else '一次確認済','総会資料','保留' if n_ in unread else '',shin_url(n_),note])
    r+=1
m=r-1
for c,wd in enumerate([12,34,26,12,12,16,18,16,12,12,11,44,44],1): w2.column_dimensions[get_column_letter(c)].width=wd
for c in range(1,14):
    cell=w2.cell(1,c); cell.fill=hdr_fill; cell.font=hdr_font; cell.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True); cell.border=border
for rr in range(2,m+1):
    for c in range(1,14):
        cell=w2.cell(rr,c); cell.font=base; cell.alignment=wrap; cell.border=border
    for c in (1,4,5): w2.cell(rr,c).number_format='yyyy-mm-dd'
w2.freeze_panes='C2'; w2.auto_filter.ref=f'A1:M{m}'
w2.conditional_formatting.add(f'E2:E{m+200}',FormulaRule(formula=['AND($E2<>"",$E2>=TODAY(),$E2<=TODAY()+31)'],fill=PatternFill('solid',bgColor='F4B183',fgColor='F4B183')))
w2.conditional_formatting.add(f'E2:E{m+200}',FormulaRule(formula=['AND($E2<>"",$E2<TODAY())'],font=Font(color='808080')))
w2.conditional_formatting.add(f'G2:G{m+200}',FormulaRule(formula=['$G2<>""'],fill=PatternFill('solid',bgColor='FFF2CC',fgColor='FFF2CC')))
w2.row_dimensions[1].height=30

# ---- 凡例
w3=wb.create_sheet('凡例・使い方')
lines=[
('このシートについて',''),
('目的','診療報酬改定と薬価収載のスケジュールを、日付順に一覧する。'),
('作成日','2026-12-09'),
('タイムラインの読み方',''),
('日付の色','黄色は今日以降の日付。灰色の帯は月が交互に変わる目印。'),
('区分の色','中医協・基本方針は青、諮問・答申は濃い青、告示・通知は緑、適用開始は濃い緑、薬価収載は薄い橙、14日制限解除は橙、報道・見通しは黄、検証・報告は紫。'),
('絞り込み','1行目のフィルターで、区分・領域・月・検証状態を絞り込める。'),
('新薬タブの計算',''),
('制限開始日','収載予定日の翌月1日。'),
('制限解除日','制限開始日の1年後。中医協資料（総－3－2）に「薬価基準収載の翌月の初日から1年間は、原則、1回14日分を限度」とある（平成22年10月27日中医協了承）。例：2025-11-12収載のネクセトール錠180mgは2026-12-01。'),
('14日ルールの対象（目安）','承認区分に新有効成分、新医療用配合剤、新投与経路のいずれかを含む行を「対象（目安）」とした。新用量・新効能・剤形追加のみの行は「要確認」。通知の定義では未照合。'),
('14日ルールの例外（案）','中医協総会の資料にある例外の案（30日、20日、制限なし）。了承されたかは議事録で未確認。2026-04-15と2026-05-20の回は資料の文字が取れず未確認。'),
('発売日','企業の発表は未調査。厚労省の総会資料には発売日がない。'),
('銘柄名','総会資料の一覧の表記。長い名称は途中で切れている場合がある。'),
('語彙（調整役の「語彙」タブが正本）',''),
('①検証状態','一次確認済、未照合、見通し、棚卸しのみ、未調査。'),
('②根拠の種類','法律、政令、省令・施行規則、告示、通知、事務連絡、学会ガイドライン、添付文書・審査報告書、民間記事、総説・二次資料、このリポジトリの解釈。'),
('②の補足','「総会一覧」「総会資料」「厚労省の改定ページ」は、語彙に該当する語がないため仮に使った。語の追加は調整役に連絡する。'),
('③補足フラグ','食い違いあり、保留。'),
('読んだ範囲',''),
('厚労省の改定ページと中医協の総会一覧','ページ全体を読んだ。総会の議事録・資料の本文は、収載品目と14日ルールの資料以外は未読。'),
('告示第69号','制定文を読み、適用日（令和8年6月1日）を確認した。'),
('新規薬価収載の資料','10回分（2025-10〜2026-12）の新医薬品一覧表から、銘柄名・承認区分・収載予定日を取った。収載の実際の告示は未照合。'),
('報道・見通しの行','記事の見出しとリードのみ。本文は未読。'),
('更新のしかた','行を足したら、月・色・フィルターは自動で追従する（フィルター範囲は必要に応じて広げる）。'),
]
for a,b in lines: w3.append([a,b])
w3.column_dimensions['A'].width=34; w3.column_dimensions['B'].width=110
for rr in range(1,len(lines)+1):
    a=w3.cell(rr,1); b=w3.cell(rr,2)
    a.font=Font(name=FONT,size=10,bold=True); b.font=base; a.alignment=wrap; b.alignment=wrap
    if not b.value:
        a.fill=PatternFill('solid',fgColor='D9E1F2')
        w3.cell(rr,2).fill=PatternFill('solid',fgColor='D9E1F2')

wb.save('out/chozai_timeline_20261209.xlsx')
print('timeline rows',len(ev),'drug rows',m-1)
from collections import Counter
print(Counter(e[1] for e in ev))
