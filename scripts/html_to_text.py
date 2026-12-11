import sys,re
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.out=[]; s.skip=0; s.href=None
    def handle_starttag(s,t,a):
        if t in('script','style','noscript'): s.skip+=1
        if t in('p','div','li','h1','h2','h3','h4','tr','br','section','article'): s.out.append('\n')
        if t=='a': s.href=dict(a).get('href')
    def handle_endtag(s,t):
        if t in('script','style','noscript'): s.skip-=1
        if t=='a' and s.href: s.out.append(f' <{s.href}>'); s.href=None
    def handle_data(s,d):
        if not s.skip and d.strip(): s.out.append(d.strip())
p=P(); p.feed(open(sys.argv[1],encoding='utf-8',errors='replace').read())
t=re.sub(r'\n\s*\n+','\n',' '.join(p.out).replace(' \n','\n').replace('\n ','\n'))
print(t)
