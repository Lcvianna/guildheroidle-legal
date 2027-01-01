# 01/01/2027: junta as fichas curtas (mascotes por tier, chefes, baús) e deixa redirecionamento nos endereços antigos.
import re,os,glob,copy
from bs4 import BeautifulSoup as B
R='/home/claude/site-previa/'; SITE='https://guildheroidle.com/'
PRE={'pt':'','en':'en/','es':'es/','ja':'ja/','zh':'zh/'}; HL={'pt':'pt-BR','en':'en','es':'es','ja':'ja','zh':'zh-CN'}
rd=lambda p:open(R+p,encoding='utf-8').read()
def wr(p,s): os.makedirs(os.path.dirname(R+p) or '.',exist_ok=True); open(R+p,'w',encoding='utf-8',newline='\n').write(s)
pet={}; boss=[]; 
b=B(rd('wiki/colecao-mascotes.html'),'html.parser')
for a in b.select('.wrap a.card.pet'):
    sl=a['href'].split('/')[-1][:-5]; im=a.img['src']; m=re.search(r'pet\.(\w+)\.',im); pet[sl]='guilda' if m.group(1)=='guild' else None if m.group(1)=='special' or sl=='fenix-de-gelo' else 'tier-'+m.group(1)
G={}
for s,g in pet.items():
    if g: G.setdefault(g,[]).append(s)
print({k:len(v) for k,v in G.items()})
boss=[a['href'].split('/')[-1][:-5] for a in B(rd('wiki/chefes.html'),'html.parser').select('.wrap a.card.pet') if a['href'].startswith('chefes/')]
assert len(boss)==11
GEM={'pt':[('Elas não se perdem: dá para tirar e colocar em outra peça quando trocar de equipamento.','Pense bem antes de encaixar: tirar uma gema é arriscado, e ela pode perder tiers ou quebrar.'),('Tirar é grátis: a gema volta para o estoque.','@'),('Tirar uma gema é grátis: ela volta para o estoque.','@')],
'en':[("They're never lost: you can remove them and put them in another piece when you change equipment.",'Think before socketing: removing a gem is risky, and it can lose tiers or break.'),('Removing is free: the gem goes back to storage.','@'),('Removing a gem is free: it goes back to storage.','@')],
'es':[('No se pierden: puedes quitarlas y ponerlas en otra pieza al cambiar de equipo.','Piénsalo antes de engarzar: quitar una gema es arriesgado, y puede perder tiers o romperse.'),('Quitarlas es gratis: la gema vuelve al almacén.','@'),('Quitar una gema es gratis: vuelve al almacén.','@')],
'ja':[('失われることはなく、装備を替えるときに外して別の装備に付けられます。','はめる前によく考えましょう。外すのは危険で、ティアが下がったり壊れたりします。'),('外すのは無料で、宝石は倉庫に戻ります。','@'),('外すのは無料で、倉庫に戻ります。','@')],
'zh':[('它们不会丢失：更换装备时可以取下并装到另一件上。','镶嵌前请三思：取下宝石有风险，可能会降阶或碎裂。'),('取下免费：宝石会回到仓库。','@'),('取下宝石免费：它会回到仓库。','@')]}
ba=open('/mnt/user-data/outputs/c162/Balance.cs',encoding='utf-8').read(); gv=[round(float(re.search(r'GemRemove'+k+r'Chance\s*=\s*([\d.]+)f',ba).group(1))*100) if 0 else round(float(re.search(r'GemRemove'+k+r'Chance\s*=\s*([\d.]+)f',ba).group(1))*100) for k in('Keep','DownOne','DownTwo')]; gv.append(100-sum(gv)); print('gema',gv)
RULE={'pt':'Tirar é arriscado: {}% de chance de a gema voltar inteira, {}% de cair 1 tier, {}% de cair 2 tiers e {}% de quebrar.','en':'Removing is risky: {}% chance the gem comes back intact, {}% to drop 1 tier, {}% to drop 2 tiers and {}% to break.','es':'Quitarla es arriesgado: {}% de que la gema vuelva intacta, {}% de bajar 1 tier, {}% de bajar 2 tiers y {}% de romperse.','ja':'外すのは危険です：そのまま戻る確率{}%、1ティア下がる{}%、2ティア下がる{}%、壊れる{}%。','zh':'取下有风险：{}%完好返还，{}%降1阶，{}%降2阶，{}%碎裂。'}
def head_urls(s,path):  # canonical + alternates do caminho 'path' (ex.: wiki/mascotes/tier-1.html)
    for l in s.select('link[rel=alternate],link[rel=canonical]'): l.decompose()
    h=s.head
    def add(rel,href,hl=None):
        t=s.new_tag('link',rel=rel,href=href); 
        if hl: t['hreflang']=hl
        h.append(t); h.append('\n')
    return add
def set_urls(s,lang,path):
    add=head_urls(s,path); u=lambda l:SITE+PRE[l]+(path[:-10] if path.endswith('index.html') else path)
    add('canonical',u(lang)); [add('alternate',u(l),HL[l]) for l in PRE]; add('alternate',u('en'),'x-default')
def no_ads(s):
    for x in s.select('.ad-rodape,ins.adsbygoogle'): x.decompose()
    for x in s.select('script'):
        if 'adsbygoogle' in str(x): x.decompose()
    from bs4 import Comment
    for c in s.find_all(string=lambda t:isinstance(t,Comment) and 'wiki_rodape' in t): c.extract()
SW="function sw(b,k){const p=b.closest('.portrait'),i=p.querySelector('.pic img');i.src=i.dataset[k];p.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b))}"
def sheet(s,slug,title):
    sh=s.select_one('.sheet'); [x.decompose() for x in sh.select('script')]
    for i in sh.select('#pimg'): del i['id']
    sec=s.new_tag('section',id=slug,style='scroll-margin-top:80px'); h=s.new_tag('h2'); h.string=title; sec.append(h); sec.append(sh.extract()); return sec,sh
STUB={'pt':'Esta página mudou de lugar.','en':'This page has moved.','es':'Esta página se ha movido.','ja':'このページは移動しました。','zh':'此页面已移动。'}
def stub(path,lang,to):
    wr(path,f'<!DOCTYPE html><html lang="{HL[lang]}"><head><meta charset="utf-8"><title>Guild Hero Idle</title><meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{to.split("#")[0]}"><meta http-equiv="refresh" content="0;url=/{to}"></head><body><p>{STUB[lang]} <a href="/{to}">→</a></p></body></html>\n')
for L,P in PRE.items():
    W=P+'wiki/'; pages={sl:B(rd(W+f'mascotes/{sl}.html'),'html.parser') for sl in pet}
    RAR={g:(pages[v[0]].select_one('.kv .r').get_text(strip=True)) for g,v in G.items()}
    for g,sls in G.items():
        base=copy.copy(pages[sls[0]]) if 0 else B(rd(W+f'mascotes/{sls[0]}.html'),'html.parser')
        col=B(rd(W+'colecao-mascotes.html'),'html.parser'); h1=col.select_one('.head h1').get_text(strip=True)
        rar=pages[sls[0]].select_one('.kv .r').get_text(strip=True); gname=None
        if g=='guilda':
            hs=col.select('.wrap h2'); c=[a for a in col.select('.wrap a.card.pet') if sls[0] in a['href']][0]; gname=c.find_previous('h2').get_text(strip=True)
        ttl=gname or f'{h1} · {rar}'; w=base.select_one('.wrap')
        secs=[]; names=[]; tail=[]
        for n,sl in enumerate(sls):
            s=pages[sl]; nm=s.select_one('.head h1').get_text(strip=True); names.append(nm); sec,sh=sheet(s,sl,nm); right=sh.find_all('div',recursive=False)[1]
            if g!='guilda':
                h3=right.find('h2'); rest=[h3]+list(h3.next_siblings); rest=[x.extract() for x in rest]
                if n==0: tail=rest
            else:
                h2=right.find('h2'); rest=[h2]+list(h2.next_siblings); rest=[x.extract() for x in rest]
                if n==0: tail=rest
            secs.append(sec)
        w.select_one('.head h1').string=ttl; w.select_one('.head p').string=' · '.join(names)
        w.select_one('.sheet').decompose(); pn=w.select_one('.pn'); foot=w.find('footer')
        for x in secs: foot.insert_before(x)
        for x in tail: foot.insert_before(x)
        sc=base.new_tag('script'); sc.string=SW; foot.insert_before(sc)
        pn.clear(); ks=list(G); k=ks.index(g); 
        pn.extract(); foot.insert_before(pn)
        for d,kk in ((0,(k-1)%len(ks)),(1,(k+1)%len(ks))):
            src=pages[sls[0]].select('.pn a')[d]; a=base.new_tag('a',href=ks[kk]+'.html'); a['class']='card'; s1=base.new_tag('div'); s1['class']='s'; s1.string=src.select_one('.s').get_text(); t1=base.new_tag('div'); t1['class']='t'
            o=ks[kk]; t1.string=(h1+' · '+RAR[o]) if o!='guilda' else ( [x.find_previous('h2').get_text(strip=True) for x in col.select('.wrap a.card.pet') if G['guilda'][0] in x['href']][0]); a['data-o']=o; a.append(s1); a.append(t1); pn.append(a)
        base.title.string=f'{ttl} – '+base.title.get_text().split(' – ')[-1]; base.select_one('meta[name=description]')['content']=ttl+': '+', '.join(names)+'.'
        base.select_one('.crumb b').string=ttl
        for o in base.select('.lang-sel option'): o['value']=re.sub(r'[^/]+\.html$',g+'.html',o['value'])
        set_urls(base,L,f'wiki/mascotes/{g}.html'); no_ads(base); globals().setdefault('OUT',{})[W+f'mascotes/{g}.html']=str(base)
    # chefes
    c=B(rd(W+'chefes.html'),'html.parser'); foot=c.select_one('.wrap footer')
    for sl in boss:
        s=B(rd(W+f'chefes/{sl}.html'),'html.parser'); nm=s.select_one('.head h1').get_text(strip=True); pp=s.select_one('.head p').get_text(strip=True)
        if sl=='lich': nm=s.title.get_text().split(' – ')[0]
        sec,sh=sheet(s,sl,nm); h=sh.find('h2'); h.name='h3'
        for x in sh.find_all('h2'): x.name='h3'
        foot.insert_before(sec)
    OUT[W+'chefes.html']=str(c).replace('"../img/','"img/').replace('"../elementos.html','"elementos.html')
def links(t,inpet=False):
    def f(m):
        sl=m.group(2); return (m.group(1)+G_[sl]) if sl in G_ else m.group(0)
    t=re.sub(r'((?:href="|value=")(?:[^"]*/)?mascotes/)([a-z-]+)\.html',lambda m:m.group(1)+f'{pet[m.group(2)]}.html#{m.group(2)}' if pet.get(m.group(2)) else m.group(0),t)
    if inpet: t=re.sub(r'(href=")([a-z-]+)\.html"',lambda m:m.group(1)+f'{pet[m.group(2)]}.html#{m.group(2)}"' if pet.get(m.group(2)) else m.group(0),t)
    t=re.sub(r'(href="(?:[^"]*/)?)chefes/([a-z-]+)\.html',lambda m:m.group(1)+('chefes.html' if not m.group(1).endswith('wiki/') else 'chefes.html')+'#'+m.group(2),t)
    t=re.sub(r'(href="(?:[^"]*/)?)baus/([a-z-]+)\.html',lambda m:m.group(1)+'baus.html',t); return t
for p,t in OUT.items(): wr(p,t)
for L,P in PRE.items():
    W=P+'wiki/'
    for sl,g in pet.items():
        if g: stub(W+f'mascotes/{sl}.html',L,W+f'mascotes/{g}.html#{sl}')
    for sl in boss: stub(W+f'chefes/{sl}.html',L,W+f'chefes.html#{sl}')
    for sl in('monstro','fase','boss','boss-final'): stub(W+f'baus/{sl}.html',L,W+'baus.html')
    for f in glob.glob(R+W+'**/*.html',recursive=True):
        q=f[len(R):]; t=open(f,encoding='utf-8').read()
        if 'http-equiv="refresh"' in t: continue
        s=B(t,'html.parser'); no_ads(s)
        if not s.select_one('link[rel=canonical]'): set_urls(s,L,q[len(P):])
        t=links(str(s),'/mascotes/' in q)
        for a,n in GEM[L]:
            if n=='@': n=RULE[L].format(*gv)
            if a in t: t=t.replace(a,n); print(q,'gema ok')
        open(f,'w',encoding='utf-8',newline='\n').write(t)
