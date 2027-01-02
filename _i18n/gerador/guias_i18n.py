# Monta os guias em en/es/ja/zh a partir de guias.py + guias_<idioma>.txt. Uso: python3 guias_i18n.py (na raiz do repositório)
import sys,re,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True
from seg_guias import segs,SP,GU
from bs4 import BeautifulSoup as B
SITE='https://guildheroidle.com/'; S=segs(); by={g[0]:g for g in GU}
rd=lambda p:open(p,encoding='utf-8').read()
def wr(p,s): os.makedirs(os.path.dirname(p) or '.',exist_ok=True); open(p,'w',encoding='utf-8',newline='\n').write(s)
ALL=[('pt','','pt-BR','Português'),('en','en/','en','English'),('es','es/','es','Español'),('ja','ja/','ja','日本語'),('zh','zh/','zh-CN','中文')]
T={
'en':dict(g='Guides',rel='Read also',by='Made by lcvianna · Updated January 1, 2027',all='See all guides →',b1='Read the guides',h2='Guides for a good start',n='See all 11 guides',desc='Strategy and tips from the people who make the game, from your first hero to World Mode.',intro='The wiki shows the tables. Here we explain <b>what to do with them</b>: what to spend on first, how to build a party and how to beat each boss.',gr=('Getting started','Getting stronger','Bosses and endgame'),ex='Explore',k='strategy tips how to play'),
'es':dict(g='Guías',rel='Lee también',by='Hecho por lcvianna · Actualizado el 1 de enero de 2027',all='Ver todas las guías →',b1='Leer las guías',h2='Guías para empezar bien',n='Ver las 11 guías',desc='Estrategia y consejos de quien hace el juego, del primer héroe al modo Mundial.',intro='La wiki muestra las tablas. Aquí explicamos <b>qué hacer con ellas</b>: en qué orden gastar, cómo formar el grupo y cómo vencer a cada jefe.',gr=('Para empezar','Hacerse más fuerte','Jefes y final del juego'),ex='Explorar',k='estrategia consejos como jugar'),
'ja':dict(g='ガイド',rel='あわせて読みたい',by='制作：lcvianna · 2027年1月1日更新',all='すべてのガイドを見る →',b1='ガイドを読む',h2='はじめてのためのガイド',n='11のガイドをすべて見る',desc='最初のヒーローからワールドモードまで、制作者による攻略とヒント。',intro='Wikiには表が載っています。ここでは<b>その活かし方</b>を説明します。何から使うか、パーティの組み方、各ボスの倒し方。',gr=('はじめに','もっと強くなる','ボスと終盤'),ex='探索',k='攻略 ヒント 遊び方'),
'zh':dict(g='指南',rel='延伸阅读',by='制作：lcvianna · 更新于2027年1月1日',all='查看全部指南 →',b1='阅读指南',h2='新手入门指南',n='查看全部11篇指南',desc='来自游戏制作者的攻略与技巧，从第一位英雄到世界模式。',intro='Wiki 提供数据表，这里则讲解<b>如何运用它们</b>：资源先花在哪里、如何组建队伍，以及如何击败每个首领。',gr=('入门','变得更强','首领与终局'),ex='探索',k='攻略 技巧 玩法')}
G3=(('primeiras-horas','montar-party','rotina-diaria'),('ordem-das-runas','equipamento','mina-e-materiais','mascotes-qual-usar','moedas-da-guilda'),('chefes-das-regioes','chefes-supremos','modo-mundial'))
CSS='<style>.guia{max-width:800px;font-size:16px}.guia h2{margin-top:38px}.guia ol{padding-left:22px}.guia td{white-space:normal}.data{color:var(--muted);font-size:13px;margin:0 0 18px}</style>'
def sel(l,p):
    return '<select aria-label="Language" class="lang-sel" onchange="location.href=this.value">'+''.join(f'<option{" selected=\"\"" if k==l else ""} value="/{d}wiki/guias/{p}">{n}</option>' for k,d,_,n in ALL)+'</select>'
def alt(p):
    q=re.sub('index.html$','',p)
    return ''.join(f'<link href="{SITE}{d}wiki/guias/{q}" hreflang="{h}" rel="alternate"/>' for _,d,h,_n in ALL)+f'<link href="{SITE}en/wiki/guias/{q}" hreflang="x-default" rel="alternate"/>'
def num(x,l):
    h={'en':'{} h','es':'{} h','ja':'{}時間','zh':'{}小时'}[l]; m={'ja':'{}時間{}分','zh':'{}小时{}分'}.get(l,'{} h {}')
    y=re.fullmatch(r'(\d+) h (\d+)',x)
    if y: return m.format(*y.groups())
    y=re.fullmatch(r'(\d+) h a (\d+) h',x)
    if y: return h.format(y[1]+'–'+y[2])
    x=re.sub(r'^(\d+) a (\d+)$',r'\1–\2',x); x=re.sub(r'^(\d+) h$',lambda z:h.format(z[1]),x)
    return x if l=='es' else x.translate(str.maketrans(',.','.,'))
for l,t in T.items():
    tr=dict(zip(S,[x.split(' ',1)[1] for x in rd(os.path.dirname(os.path.abspath(__file__))+f'/guias_{l}.txt').splitlines()])); assert len(tr)==len(S)
    def body_of(h):
        out=[];i=0
        def one(x):
            y=x.strip()
            if not y: return x
            return x.replace(y,tr.get(y) or num(y,l))
        for m in SP.finditer(h): out+= [one(h[i:m.start()]),m.group(0)]; i=m.end()
        return ''.join(out)+one(h[i:])
    def card(x,up): g=by[x]; return f'<a class="card row" href="{up}{x}.html"><span class="ico"><img alt="" loading="lazy" src="/wiki/img/{g[3]}.webp"/></span><div><div class="t">{tr[g[1]]}</div><div class="s">{tr[g[2]]}</div></div></a>'
    nav=lambda up,on:f'<div class="grp">{t["g"]}</div><div class="nav"><a data-k="{t["g"]} Guias {t["k"]}" href="{up}guias/index.html"{on}><span class="ico"><img alt="" loading="lazy" src="/wiki/img/ui_map.webp"/></span>{t["g"]}<span class="n">{len(GU)}</span></a></div>'
    shell=re.sub(r'<div class="grp">'+t['g']+r'</div><div class="nav">.*?</div>','',rd(f'{l}/wiki/gemas.html'),flags=re.S)
    def page(p,title,desc,crumb,ico,ban,body):
        s=B(shell,'html.parser'); w=s.select_one('.wrap'); foot=str(w.find('footer')); w.clear()
        s.title.string=title+' – Guild Hero Idle'; s.select_one('meta[name=description]')['content']=desc
        for e in s.select('link[rel=alternate],link[rel=canonical],meta[property^="og:"]'): e.decompose()
        url=SITE+f'{l}/wiki/guias/'+re.sub('index.html$','',p)
        s.head.append(B(alt(p)+f'<link href="{url}" rel="canonical"/><meta property="og:title" content="{title}"/><meta property="og:description" content="{desc}"/><meta property="og:image" content="{SITE}img/capa.jpg"/>','html.parser'))
        for a in s.select('.nav a.on'): a['class']=[c for c in a['class'] if c!='on']
        s.select_one('select.lang-sel').replace_with(B(sel(l,p),'html.parser')); c=s.select_one('.crumb'); c.clear(); c.append(B(crumb,'html.parser'))
        h=re.sub(r'(href|src)="(?!https?:|/|#|mailto:|\.\./)([^"]+)"',r'\1="../\2"',str(s)); h=h.replace('href="../index.html">Wiki','href="../index.html">Wiki')
        for a,b in cr: h=h.replace(a,b)
        hd=f'<div class="head"><img alt="" class="bgimg" src="/wiki/img/{ban}.webp"/><div class="in"><div class="big"><img alt="" src="/wiki/img/{ico}.webp"/></div><div><h1>{title}</h1><p>{desc}</p></div></div></div>'
        assert '<div class="wrap"></div>' in h; h=h.replace('<div class="wrap"></div>','<div class="wrap">'+hd+body+foot+'</div>')
        m=re.search(r'<div class="grp">[^<]*</div><div class="nav">.*?</div>',h,re.S); h=h[:m.end()]+nav('../',' class="on"')+h[m.end():]
        wr(f'{l}/wiki/guias/{p}',h)
    cr=[('href="../@/','href="')]
    for i,g in enumerate(GU):
        o=[GU[(i+k)%len(GU)][0] for k in(1,2)]
        b=CSS+f'<article class="guia"><p class="data">{t["by"]}</p>'+'\n'.join(body_of(x) for x in g[5:])+f'</article><h2>{t["rel"]}</h2><div class="grid g2">'+''.join(card(x,'') for x in o)+'</div>'
        page(g[0]+'.html',tr[g[1]],tr[g[2]],f'<a href="index.html">Wiki</a><i>/</i><a href="@/index.html">{t["g"]}</a><i>/</i><b>{tr[g[1]]}</b>',g[3],g[4],b)
    page('index.html',t['g'],t['desc'],f'<a href="index.html">Wiki</a><i>/</i><b>{t["g"]}</b>','ui_map','banner_guild',f'<p>{t["intro"]}</p>'+''.join(f'<h2>{a}</h2><div class="grid g2">'+''.join(card(x,'') for x in xs)+'</div>' for a,xs in zip(t['gr'],G3)))
    # menu lateral
    for f in glob.glob(f'{l}/wiki/**/*.html',recursive=True):
        h=rd(f)
        if 'http-equiv="refresh"' in h or '/guias/' in f or f'<div class="grp">{t["g"]}</div>' in h: continue
        m=re.search(r'<div class="grp">[^<]*</div><div class="nav">.*?</div>',h,re.S)
        if not m: print('sem menu',f); continue
        wr(f,h[:m.end()]+nav('../'*os.path.relpath(f,l+'/wiki').count('/'),'')+h[m.end():])
    # início da wiki e do site
    h=rd(f'{l}/wiki/index.html'); k=f'<h2>{t["ex"]}</h2>'
    if f'<h2>{t["g"]}</h2>' not in h: assert h.count(k)==1; wr(f'{l}/wiki/index.html',h.replace(k,f'<h2>{t["g"]}</h2><div class="grid g2">'+''.join(card(x,'guias/') for x in('primeiras-horas','montar-party','chefes-das-regioes','ordem-das-runas'))+f'</div><p><a href="guias/index.html">{t["all"]}</a></p>\n'+k))
    h=rd(f'{l}/index.html')
    if 'class="guides"' not in h:
        k=f'<a class="btn s" href="/{l}/wiki/">'; assert h.count(k)==1 and h.count('<section class="about">')==1
        h=h.replace(k,f'<a class="btn s" href="/{l}/wiki/guias/">{t["b1"]}</a>'+k)
        h=h.replace('<section class="about">',f'<h2>{t["h2"]}</h2><div class="guides">'+''.join(f'<a href="/{l}/wiki/guias/{x}.html"><b>{tr[by[x][1]]}</b><span>{tr[by[x][2]]}</span></a>' for x in('primeiras-horas','montar-party','ordem-das-runas','chefes-das-regioes','mascotes-qual-usar','rotina-diaria'))+f'</div><p><a href="/{l}/wiki/guias/">{t["n"]}</a></p><section class="about">'); wr(f'{l}/index.html',h)
# seletor de idioma e hreflang nos guias em português
css=re.search(r'<style>\.lang-sel\{.*?</style>',rd('en/wiki/runas.html'),re.S).group(0)
for f in glob.glob('wiki/guias/*.html'):
    h=rd(f); p=os.path.basename(f)
    if 'aria-label="Language"' in h: continue
    if '.lang-sel{' not in h: h=h.replace('</head>',css+'</head>',1)
    h=h.replace('</head>',alt(p)+'</head>',1); m=re.search(r'<div class="crumb">.*?</div>',h,re.S); wr(f,h[:m.end()]+sel('pt',p)+h[m.end():])
# mapa do site
x=rd('sitemap.xml'); n=0
for l in T:
    for p in ['']+[g[0]+'.html' for g in GU]:
        u=f'{SITE}{l}/wiki/guias/{p}'
        if f'<loc>{u}</loc>' not in x: x=x.replace('</urlset>',f'<url><loc>{u}</loc><lastmod>2027-01-01</lastmod></url>\n</urlset>'); n+=1
wr('sitemap.xml',x); print('ok; novas no mapa',n)
