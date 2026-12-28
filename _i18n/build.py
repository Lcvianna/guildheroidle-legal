import json,re,os,sys,glob,copy
sys.path.insert(0,'/tmp/wl')
from seg import *
from bs4 import BeautifulSoup, NavigableString, Comment
ROOT='/home/claude/guildheroidle-legal'
LANGS=['en','es','ja','zh']
HL={'pt':'pt-BR','en':'en','es':'es','ja':'ja','zh':'zh-CN'}
TAG=re.compile(r'<[^>]+>')
keys=json.load(open('/tmp/wl/keys.json')); items=json.load(open('/tmp/wl/items.json'))
ul=json.load(open('/tmp/wl/uniq.json'))
k2id={k:i for i,k in enumerate(keys)}
id2u={}
for ui,(t,ids) in enumerate(ul):
    for i in ids: id2u[i]=ui
LOC={}
for l in LANGS:
    d={}
    for line in open(f'/mnt/user-data/uploads/GuildHeroIdle/Assets/_Project/Resources/Loc/{l}.txt',encoding='utf-8'):
        if '\t' in line:
            a,b=line.rstrip('\n').split('\t',1); d[a]=b
    LOC[l]=d
FIN={l:{int(k):v for k,v in json.load(open(f'/tmp/wl/final_{l}.json')).items()} for l in LANGS}
for k,v in FIN['es'].items(): FIN['es'][k]=v.replace('Envío del Gremio','Remesa del Gremio').replace('envío del Gremio','remesa del Gremio')
M=re.compile(r'^((?:⟦\d+⟧)*)(\s*)(.*?)(\s*)((?:⟦\d+⟧)*)$',re.S)
def numconv(s,l):
    if l=='es': return s
    s=re.sub(r'(\d),(\d)','\\1\x00\\2',s)
    s=re.sub(r'(?<![\d.])(\d{1,3})((?:\.\d{3})+)(?![\d.])',lambda m:m.group(1)+m.group(2).replace('.',','),s)
    return s.replace('\x00','.')
def rule(t,l):
    m=M.match(t); a,core,b=m.group(1)+m.group(2),m.group(3),m.group(4)+m.group(5)
    if '⟦' in core: return None
    if core in LOC['en']: return a+LOC[l][core]+b
    if re.fullmatch(r'[\d.,×+−\-%\s/→]*\d[\d.,×+−\-%\s/→]*(s|min|h|min \d+ s)?',core):
        c=numconv(core,l)
        if l in('ja','zh'): c=re.sub(r'(\d) ?min\b',r'\1分' if l=='ja' else r'\1分钟',c); c=re.sub(r'(\d) h\b',r'\1時間' if l=='ja' else r'\1小时',c); c=re.sub(r'(\d) s\b',r'\1秒',c)
        return a+c+b
    mm=re.fullmatch(r'Nv (\d+)',core)
    if mm: return a+{'en':'Lv ','es':'Nv ','ja':'Lv ','zh':'Lv '}[l]+mm.group(1)+b
    mm=re.fullmatch(r'Nível (\d+)',core)
    if mm: return a+{'en':'Level %s','es':'Nivel %s','ja':'レベル%s','zh':'%s级'}[l]%mm.group(1)+b
    mm=re.fullmatch(r'(\d+) moedas?',core)
    if mm:
        n=mm.group(1); return a+{'en':n+(' coin' if n=='1' else ' coins'),'es':n+(' moneda' if n=='1' else ' monedas'),'ja':n+'コイン','zh':n+'金币'}[l]+b
    return None
MISS=set()
OVR={'Papel':{'en':'Role','es':'Rol','ja':'役割','zh':'定位'}}
# Lc 28/12: segmentos novos traduzidos à mão (texto PT exato → idiomas), sem precisar refazer uniq/final.
if os.path.exists(os.path.join(ROOT,'_i18n','extra.json')): OVR.update(json.load(open(os.path.join(ROOT,'_i18n','extra.json'),encoding='utf-8')))
def tr_key(k,l):
    if k in OVR: return OVR[k][l],[]
    i=k2id.get(k)
    if i is None:
        if k in LOC['en']: return LOC[l][k],[]
        MISS.add(k); return None
    if i in id2u and id2u[i] in FIN[l]: return FIN[l][id2u[i]], items[i]['tags']
    r=rule(items[i]['t'],l)
    if r is not None: return r, items[i]['tags']
    MISS.add(k); return None
def fill(t,tags):
    return re.sub(r'⟦(\d+)⟧',lambda m:tags[int(m.group(1))-1],t)
def wsplit(s):
    m=re.match(r'^(\s*)(.*?)(\s*)$',s,re.S); return m.group(1),m.group(3)
SEL_CSS='.lang-sel{margin-left:auto;margin-right:10px;background:var(--panel2,#1c2030);color:var(--text,#e7e3d9);border:1px solid var(--line2,#363c4f);border-radius:8px;padding:4px 6px;font:13px Inter,system-ui,sans-serif;cursor:pointer}.lang-sel:focus{outline:1px solid var(--gold,#e8b84a)}'
LABELS=[('pt','Português'),('en','English'),('es','Español'),('ja','日本語'),('zh','中文')]
def url_for(l,rel): return '/'+rel if l=='pt' else f'/{l}/{rel}'
def add_lang_ui(soup,l,rel):
    head=soup.head
    for a in head.find_all('link',attrs={'rel':'alternate'}): a.decompose()
    for code,_ in LABELS:
        t=soup.new_tag('link',rel='alternate',hreflang=HL[code],href='https://guildheroidle.com'+url_for(code,rel).replace('/index.html','/'))
        head.append(t)
    t=soup.new_tag('link',rel='alternate',hreflang='x-default',href='https://guildheroidle.com'+url_for('pt',rel).replace('/index.html','/')); head.append(t)
    for old in head.find_all('style'):
        if old.string and '.lang-sel{' in old.string: old.decompose()  # Lc 28/12: rodar de novo não duplica
    st=soup.new_tag('style'); st.string=SEL_CSS; head.append(st)
    top=soup.find('div',class_='top')
    if top:
        for old in top.find_all('select',class_='lang-sel'): old.decompose()  # recria com o idioma certo marcado
    if top and not top.find('select',class_='lang-sel'):
        sel=soup.new_tag('select',attrs={'class':'lang-sel','aria-label':'Language','onchange':'location.href=this.value'})
        for code,lab in LABELS:
            o=soup.new_tag('option',value=url_for(code,rel)); o.string=lab
            if code==l: o['selected']=''
            sel.append(o)
        site=top.find('a',class_='site')
        if site: site.insert_before(sel)
        else: top.append(sel)
def fix_paths(soup,depth):
    # depth: number of dirs below wiki/ (0 for wiki/x.html)
    def fix(v):
        if not v or v.startswith(('http','/','#','mailto:','data:')): return v
        if re.search(r'\.(webp|png|jpg|jpeg|gif|svg|mp4|webm|ogg|mp3|json|css|js)(\?|#|$)',v) or v.startswith(('img/','../img/')):
            path=os.path.normpath(os.path.join('wiki/'+'x/'*depth,v))
            return '/'+path
        return v
    for el in soup.find_all(True):
        for a in ('src','data-a','data-b','poster'):
            if el.has_attr(a): el[a]=fix(el[a])
        if el.name in('a','link') and el.has_attr('href'): el['href']=fix(el['href'])
        if el.has_attr('style'): el['style']=re.sub(r'url\((["\']?)([^)"\']+)\1\)',lambda m:'url('+m.group(1)+fix(m.group(2))+m.group(1)+')',el['style'])
    for st in soup.find_all('style'):
        if st.string: st.string=re.sub(r'url\((["\']?)([^)"\']+)\1\)',lambda m:'url('+m.group(1)+fix(m.group(2))+m.group(1)+')',st.string)
def translate_js(soup,l):
    for sc in soup.find_all('script'):
        t=sc.string or ''
        m=re.search(r'const D=(\{.*?\});\n',t,re.S)
        if not m: continue
        D=json.loads(m.group(1))
        def T(s):
            r=tr_key(s,l)
            return fill(*r) if r else s
        D['chests']={T(k):v for k,v in D['chests'].items()}
        D['rar']=[T(x) for x in D['rar']]; D['diff']=[T(x) for x in D['diff']]
        t=t.replace(m.group(1),json.dumps(D,ensure_ascii=False))
        tot={'en':'Total luck: +','es':'Suerte total: +','ja':'合計の運：+','zh':'总幸运：+'}[l]
        t=t.replace('Sorte total: +',tot)
        if l!='es': t=t.replace(".replace('.',',')","")
        sc.string=t
def translate_page(src,l):
    html=open(src,encoding='utf-8').read()
    soup=BeautifulSoup(html,'lxml')
    rel=os.path.relpath(src,ROOT)
    segs=segments(soup)
    for kind,x in segs:
        if kind.startswith('attr:'): continue
        k=key_of(kind,x)
        r=tr_key(k,l)
        if not r: continue
        t,tags=r
        if kind=='title': x.string=fill(t,tags)
        elif kind=='meta': x['content']=fill(t,tags)
        elif kind=='text':
            a,b=wsplit(str(x)); x.replace_with(NavigableString(a+fill(t,tags)+b))
        elif kind=='html':
            a,b=wsplit(x.decode_contents())
            frag=BeautifulSoup(a+fill(t,tags)+b,'html.parser')
            x.clear()
            for c in list(frag.contents): x.append(c)
    # second pass for attributes
    for el in soup.body.find_all(True):
        for a in ATTRS:
            v=el.get(a)
            if v and LET.search(v) and len(v.strip())>1:
                r=tr_key(v.strip(),l)
                if r: el[a]=fill(*r)
        if el.has_attr('data-k'):
            el['data-k']=(el.get_text(' ',strip=True)+' '+el['data-k']).strip()
    if l!='es':
        for ns in list(soup.body.find_all(string=True)):
            if ns.parent.name in ('script','style') or isinstance(ns,Comment): continue
            v=str(ns)
            if not LET.search(v) and re.search(r'\d[.,]\d',v):
                nv=numconv(v,l)
                if nv!=v: ns.replace_with(NavigableString(nv))
    translate_js(soup,l)
    soup.html['lang']=HL[l]
    depth=rel.count('/')-1
    fix_paths(soup,depth)
    add_lang_ui(soup,l,rel)
    out=os.path.join(ROOT,l,rel)
    os.makedirs(os.path.dirname(out),exist_ok=True)
    s=str(soup)
    if not s.lower().startswith('<!doctype'): s='<!DOCTYPE html>'+s
    open(out,'w',encoding='utf-8').write(s)
def pt_page(src):
    soup=BeautifulSoup(open(src,encoding='utf-8').read(),'lxml')
    rel=os.path.relpath(src,ROOT)
    add_lang_ui(soup,'pt',rel)
    s=str(soup)
    if not s.lower().startswith('<!doctype'): s='<!DOCTYPE html>'+s
    open(src,'w',encoding='utf-8').write(s)
if __name__=='__main__':
    wf=sorted(glob.glob(ROOT+'/wiki/**/*.html',recursive=True))
    for l in LANGS:
        for f in wf: translate_page(f,l)
    print('miss',len(MISS)); 
    for k in list(MISS)[:30]: print(repr(k[:120]))
    if '--pt' in sys.argv:
        for f in wf: pt_page(f)
