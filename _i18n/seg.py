import glob,re,json,os
from bs4 import BeautifulSoup, NavigableString, Comment
ROOT='/home/claude/guildheroidle-legal'
INLINE={'b','i','em','strong','a','span','sup','sub','br','small','code','img','u','mark','abbr','s'}
ATTRS=('alt','title','placeholder','aria-label')
LET=re.compile(r'[A-Za-zÀ-ÿ]')
def files():
    fs=sorted(glob.glob(ROOT+'/wiki/**/*.html',recursive=True))+[ROOT+'/'+f for f in ('index.html','privacidade.html','termos.html','excluir-conta.html')]
    return fs
def inline_only(el):
    for d in el.descendants:
        if getattr(d,'name',None) and d.name not in INLINE: return False
    return True
def walk(el,out):
    for ch in list(el.children):
        if isinstance(ch,Comment): continue
        if isinstance(ch,NavigableString):
            if LET.search(str(ch)) and str(ch).strip(): out.append(('text',ch))
            continue
        if ch.name in ('script','style','noscript','svg','ins'): continue
        if ch.name in ('select',):
            for o in ch.find_all('option'):
                if LET.search(o.get_text()): out.append(('html',o))
            continue
        if ch.get_text(strip=True) and LET.search(ch.get_text()) and inline_only(ch) and ch.name not in INLINE|{'html','body','head'}:
            out.append(('html',ch))
        elif ch.name in INLINE and inline_only(ch) and ch.get_text(strip=True) and LET.search(ch.get_text()):
            out.append(('html',ch))
        else:
            walk(ch,out)
def segments(soup):
    out=[]
    t=soup.find('title')
    if t and t.string: out.append(('title',t))
    m=soup.find('meta',attrs={'name':'description'})
    if m and m.get('content'): out.append(('meta',m))
    walk(soup.body,out)
    for el in soup.body.find_all(True):
        for a in ATTRS:
            v=el.get(a)
            if v and LET.search(v) and len(v.strip())>1: out.append(('attr:'+a,el))
    return out
def key_of(kind,x):
    if kind=='title': return x.string.strip()
    if kind=='meta': return x['content'].strip()
    if kind=='text': return str(x).strip()
    if kind=='html': return x.decode_contents().strip()
    return x.get(kind[5:]).strip()
if __name__=='__main__':
    segs={}
    for f in files():
        soup=BeautifulSoup(open(f,encoding='utf-8').read(),'lxml')
        for kind,x in segments(soup):
            k=key_of(kind,x)
            if k: segs[k]=segs.get(k,0)+1
    keys=sorted(segs,key=lambda k:-segs[k])
    json.dump(keys,open('/tmp/wl/keys.json','w'),ensure_ascii=False,indent=0)
    print(len(keys),sum(len(k) for k in keys))
