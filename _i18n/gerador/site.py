import re,os,glob,datetime,sys
sys.path.insert(0,'/home/claude/g'); from guias import GU
from bs4 import BeautifulSoup as B
from PIL import Image
R='/home/claude/site-previa/'; SITE='https://guildheroidle.com/'
rd=lambda p:open(R+p,encoding='utf-8').read()
def wr(p,s): os.makedirs(os.path.dirname(R+p) or '.',exist_ok=True); open(R+p,'w',encoding='utf-8',newline='\n').write(s)
PR='/mnt/user-data/outputs/trailer/prints/'
os.makedirs(R+'img',exist_ok=True)
for k,f in (('chefes','1-chefes-gigantes'),('regioes','3-cinco-regioes'),('quadrinhos','5-historia-em-quadrinhos')):
    a=Image.open(PR+f+'.png').convert('RGB').crop((0,425,1080,1920)); a.resize((540,748),Image.LANCZOS).save(R+f'img/jogo-{k}.webp',quality=84)
a=Image.open(PR+'post-quadrado-1080.png').convert('RGB'); a.resize((760,760),Image.LANCZOS).save(R+'img/guilda.webp',quality=84)
a=Image.open(PR+'banner-playstore-1024x500.png').convert('RGB'); a.save(R+'img/capa.webp',quality=86); a.save(R+'img/capa.jpg',quality=86)
from PIL import Image as _I
a=Image.open(R+'wiki/img/wiki_herois.webp').convert('RGB'); print('fundo',a.size); a.save(R+'img/fundo.webp',quality=82)
# ---- guias
shell=B(rd('wiki/gemas.html'),'html.parser')
NAV=lambda up,on:'<div class="grp">Guias</div><div class="nav"><a data-k="Guias dicas como jogar estrategia '+' '.join(g[0].replace('-',' ') for g in GU)+f'" href="{up}guias/index.html"{on}><span class="ico"><img alt="" loading="lazy" src="{up}img/ui_map.webp"/></span>Guias<span class="n">{len(GU)}</span></a></div>'
def page(path,title,desc,crumb,head,ico,banner,body):
    s=B(str(shell),'html.parser'); w=s.select_one('.wrap'); foot=str(w.find('footer')); w.clear()
    s.title.string=title+' – Guild Hero Idle'; s.select_one('meta[name=description]')['content']=desc
    for l in s.select('link[rel=alternate],link[rel=canonical]'): l.decompose()
    s.head.append(s.new_tag('link',rel='canonical',href=SITE+re.sub('index.html$','',path)))
    for p,v in(('og:title',title),('og:description',desc),('og:image',SITE+'img/capa.jpg')): m=s.new_tag('meta'); m['property']=p; m['content']=v; s.head.append(m)
    for a in s.select('.nav a.on'): a['class']=[c for c in a['class'] if c!='on']
    s.select_one('.lang-sel').decompose(); s.select_one('.crumb').clear(); s.select_one('.crumb').append(B(crumb,'html.parser'))
    t=str(s); t=re.sub(r'(href|src)="(?!https?:|/|#|mailto:|\.\./)([^"]+)"',r'\1="../\2"',t); t=t.replace('href="../"','href="../../"')
    h=f'<div class="head"><img alt="" class="bgimg" src="../img/{banner}.webp"/><div class="in"><div class="big"><img alt="" src="../img/{ico}.webp"/></div><div><h1>{head}</h1><p>{desc}</p></div></div></div>'
    t=t.replace('<div class="wrap"></div>','<div class="wrap">'+h+body+foot+'</div>'); assert body[:40] in t,path; wr(path,t)
CSS='<style>.guia{max-width:800px;font-size:16px}.guia h2{margin-top:38px}.guia ol{padding-left:22px}.guia td{white-space:normal}.data{color:var(--muted);font-size:13px;margin:0 0 18px}</style>'
def card(g,up): return f'<a class="card row" href="{up}{g[0]}.html"><span class="ico"><img alt="" loading="lazy" src="{up}../img/{g[3]}.webp"/></span><div><div class="t">{g[1]}</div><div class="s">{g[2]}</div></div></a>'
for i,g in enumerate(GU):
    sl,ti,de,ic,ba,*bl=g; o=[GU[(i+k)%len(GU)] for k in(1,2)]
    body=CSS+'<article class="guia"><p class="data">Feito por lcvianna · Atualizado em 1º de janeiro de 2027</p>'+'\n'.join(bl)+'</article><h2>Leia também</h2><div class="grid g2">'+''.join(card(x,'') for x in o).replace('src="../img','src="../img')+'</div>'
    page(f'wiki/guias/{sl}.html',ti,de,f'<a href="../index.html">Wiki</a><i>/</i><a href="index.html">Guias</a><i>/</i><b>{ti}</b>',ti,ic,ba,body)
gi=[('Começando',('primeiras-horas','montar-party','rotina-diaria')),('Ficando mais forte',('ordem-das-runas','equipamento','mina-e-materiais','mascotes-qual-usar','moedas-da-guilda')),('Chefes e fim de jogo',('chefes-das-regioes','chefes-supremos','modo-mundial'))]
by={g[0]:g for g in GU}
body='<p>A wiki mostra as tabelas. Aqui a gente explica <b>o que fazer com elas</b>: em que ordem gastar, como montar a party e como vencer cada chefe.</p>'+''.join(f'<h2>{a}</h2><div class="grid g2">'+''.join(card(by[x],'') for x in b)+'</div>' for a,b in gi)
page('wiki/guias/index.html','Guias','Estratégia e dicas de quem faz o jogo, do primeiro herói ao modo Mundial.','<a href="../index.html">Wiki</a><i>/</i><b>Guias</b>','Guias','ui_map','banner_guild',body)
# menu lateral em todas as páginas PT
for f in glob.glob(R+'wiki/**/*.html',recursive=True):
    t=open(f,encoding='utf-8').read()
    if 'http-equiv="refresh"' in t or '<div class="grp">Guias</div>' in t: continue
    d=os.path.relpath(f,R+'wiki').count('/'); up='../'*d; on=' class="on"' if '/guias/' in f else ''
    m=re.search(r'(<div class="grp">Início</div><div class="nav">.*?</div>)',t,re.S); t=t[:m.end()]+NAV(up,on)+t[m.end():]; open(f,'w',encoding='utf-8',newline='\n').write(t)
t=rd('wiki/index.html'); t=t.replace('<h2>Explorar</h2>','<h2>Guias</h2><div class="grid g2">'+''.join(card(by[x],'guias/').replace('guias/../','') for x in('primeiras-horas','montar-party','chefes-das-regioes','ordem-das-runas'))+'</div><p><a href="guias/index.html">Ver todos os guias →</a></p>\n<h2>Explorar</h2>',1); wr('wiki/index.html',t)
# ---- páginas iniciais
S={
'pt':dict(d='',lang='pt-BR',credito='Feito por lcvianna',desc='Monte sua guilda de heróis, lute sozinho enquanto faz outras coisas e evolua com equipamentos, runas, mascotes e muito mais. Para Android.',title='Guild Hero Idle – RPG idle de fantasia para Android',tag='RPG idle de fantasia',lead='Monte sua party de até 4 heróis e deixe eles lutarem sozinhos pelas regiões do mapa, mesmo com o jogo fechado. Volte para abrir baús, forjar equipamentos, chocar mascotes e subir de rank na Guilda dos Nobres Vigaristas.',a='Somente para Android',i='Em breve para iOS',b1='Ler os guias',b2='Abrir a Wiki',
 how='Como o jogo funciona',hw=[('Eles lutam, você decide','Os heróis avançam sozinhos, fase após fase. Você escolhe quem entra na party, a ordem da fila, as habilidades e o equipamento.'),('A cidade trabalha com o jogo fechado','Mineiros buscam minério, ovos chocam e o caldeirão ferve enquanto você está fora. Na volta, é só recolher.'),('As chances são públicas','Cada baú, ovo e roleta tem a probabilidade publicada na wiki, em porcentagem. O que é sorteado, você pode conferir.')],
 sh='Dentro do jogo',caps=['Chefes com habilidades e fúria próprias','5 regiões, da floresta à geleira','A história contada em quadrinhos'],he='Os 9 heróis',num=[('9','heróis'),('44','mascotes'),('51','inimigos e chefes'),('5','dificuldades')],ab='Quem faz',abt='Guild Hero Idle é feito por <b>lcvianna</b>, de forma independente. Dúvidas, ideias ou problemas: escreva para a gente.',
 f=['Política de Privacidade','Termos de Uso','Excluir conta'],fl=['privacidade.html','termos.html','excluir-conta.html'],names=['Guerreiro','Maga','Arqueira','Clériga','Lutador','Encantador','Monge','Pistoleira','Assassina']),
'en':dict(d='en/',lang='en',credito='Made by lcvianna',desc='Build your guild of heroes, let them fight while you do other things, and grow with gear, runes, pets and more. For Android.',title='Guild Hero Idle – fantasy idle RPG for Android',tag='Fantasy idle RPG',lead='Build a party of up to 4 heroes and let them fight through the map on their own, even with the game closed. Come back to open chests, forge gear, hatch pets and rise through the ranks of the Guild of Noble Rogues.',a='Android only',i='Coming soon to iOS',b1=None,b2='Open the Wiki',
 how='How the game works',hw=[('They fight, you decide','Heroes advance on their own, stage after stage. You choose who joins the party, the line-up, the skills and the gear.'),('The city works while you are away','Miners bring ore, eggs hatch and the cauldron boils while the game is closed. Just collect when you return.'),('The odds are public','Every chest, egg and roulette has its odds published on the wiki, as percentages. If it is random, you can check it.')],
 sh='Inside the game',caps=['Bosses with their own skills and rage','5 regions, from forest to glacier','A story told in comics'],he='The 9 heroes',num=[('9','heroes'),('44','pets'),('51','enemies and bosses'),('5','difficulties')],ab='Who makes it',abt='Guild Hero Idle is made independently by <b>lcvianna</b>. Questions, ideas or problems: write to us.'),
'es':dict(d='es/',lang='es',credito='Hecho por lcvianna',desc='Forma tu gremio de héroes, deja que luchen solos mientras haces otras cosas y crece con equipo, runas, mascotas y más. Para Android.',title='Guild Hero Idle – RPG idle de fantasía para Android',tag='RPG idle de fantasía',lead='Forma un grupo de hasta 4 héroes y deja que luchen solos por las regiones del mapa, incluso con el juego cerrado. Vuelve para abrir cofres, forjar equipo, incubar mascotas y subir de rango en el Gremio.',a='Solo para Android',i='Próximamente para iOS',b1=None,b2='Abrir la Wiki',
 how='Cómo funciona el juego',hw=[('Ellos luchan, tú decides','Los héroes avanzan solos, fase tras fase. Tú eliges quién entra en el grupo, el orden, las habilidades y el equipo.'),('La ciudad trabaja con el juego cerrado','Los mineros traen mineral, los huevos eclosionan y el caldero hierve mientras no estás. Al volver, solo recoge.'),('Las probabilidades son públicas','Cada cofre, huevo y ruleta tiene su probabilidad publicada en la wiki, en porcentaje. Si es un sorteo, puedes comprobarlo.')],
 sh='Dentro del juego',caps=['Jefes con habilidades y furia propias','5 regiones, del bosque al glaciar','La historia contada en cómic'],he='Los 9 héroes',num=[('9','héroes'),('44','mascotas'),('51','enemigos y jefes'),('5','dificultades')],ab='Quién lo hace',abt='Guild Hero Idle está hecho por <b>lcvianna</b>, de forma independiente. Dudas, ideas o problemas: escríbenos.'),
'ja':dict(d='ja/',lang='ja',credito='制作：lcvianna',desc='ヒーローのギルドを作り、自動で戦わせながら装備・ルーン・ペットで強くなろう。Android向け。',title='Guild Hero Idle – Android向けファンタジー放置RPG',tag='ファンタジー放置RPG',lead='最大4人のパーティを組めば、ゲームを閉じていてもヒーローたちが自動で戦い続けます。戻ったら宝箱を開け、装備を鍛え、ペットを孵し、ギルドのランクを上げましょう。',a='Android専用',i='iOS版は近日公開',b1=None,b2='Wikiを開く',
 how='ゲームの仕組み',hw=[('戦うのは彼ら、決めるのはあなた','ヒーローはステージを自動で進みます。編成、並び順、スキル、装備を選ぶのがあなたの役目です。'),('閉じていても街は動く','留守の間も鉱夫は鉱石を集め、卵は孵り、大釜は煮えます。戻ったら受け取るだけ。'),('確率はすべて公開','宝箱、卵、ルーレットの確率はWikiにパーセントで掲載。抽選はすべて確認できます。')],
 sh='ゲーム画面',caps=['固有のスキルと怒りを持つボス','森から氷河まで5つの地域','コミックで描かれる物語'],he='9人のヒーロー',num=[('9','ヒーロー'),('44','ペット'),('51','敵とボス'),('5','難易度')],ab='開発',abt='Guild Hero Idleは<b>lcvianna</b>が個人で制作しています。ご質問やご意見、不具合はメールでお寄せください。'),
'zh':dict(d='zh/',lang='zh-CN',credito='制作：lcvianna',desc='组建英雄公会，让他们自动战斗，用装备、符文和宠物不断变强。Android 版。',title='Guild Hero Idle – Android 奇幻放置RPG',tag='奇幻放置RPG',lead='组建最多4名英雄的队伍，即使关闭游戏他们也会自动战斗。回来后打开宝箱、锻造装备、孵化宠物，并提升公会段位。',a='仅限 Android',i='iOS 版即将推出',b1=None,b2='打开 Wiki',
 how='游戏玩法',hw=[('他们战斗，你来决策','英雄会自动一关接一关地前进。由你决定队伍成员、站位、技能和装备。'),('关闭游戏，城市照常运转','离开期间，矿工采矿、宠物蛋孵化、大锅熬制。回来只需领取。'),('概率全部公开','每个宝箱、宠物蛋和转盘的概率都以百分比公布在 Wiki 上，随时可查。')],
 sh='游戏画面',caps=['拥有专属技能与狂暴的首领','从森林到冰川的5个区域','以漫画讲述的故事'],he='9位英雄',num=[('9','英雄'),('44','宠物'),('51','敌人与首领'),('5','难度')],ab='制作团队',abt='Guild Hero Idle 由 <b>lcvianna</b> 独立制作。如有疑问、建议或问题，请来信。')}
KEY=['warrior','mage','archer','cleric','fighter','enchanter','monk','gunslinger','assassin']; LN=[('pt','Português'),('en','English'),('es','Español'),('zh','中文'),('ja','日本語')]
css='''
:root{--bg:#0e1016;--panel:#161922;--line:#2a2f3d;--gold:#e8c46a;--text:#e9e6df;--dim:#a7a39a}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:16px/1.65 Inter,system-ui,sans-serif}img{max-width:100%;height:auto;display:block}
a{color:var(--gold);text-decoration:none}a:hover{text-decoration:underline}
.hero{position:relative;text-align:center;overflow:hidden;border-bottom:1px solid var(--line)}
.hero:before{content:"";position:absolute;inset:0;background:url(/img/fundo.webp) 50% 45%/cover;filter:brightness(.4);transform:scale(1.02)}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,16,22,.35),rgba(14,16,22,.2) 45%,var(--bg))}
.hero>*{position:relative;z-index:1}
.top{display:flex;justify-content:flex-end;gap:6px 16px;padding:14px 22px;font-size:14px;flex-wrap:wrap}.top a{color:#d6d2c8;padding:4px 0}.top a.on{color:var(--gold);font-weight:600}
.in{max-width:820px;margin:0 auto;padding:18px 20px 54px}.in .logo{width:min(430px,80vw);margin:0 auto;filter:drop-shadow(0 8px 30px rgba(0,0,0,.7))}
.tag{font-family:Cinzel,serif;color:var(--gold);font-size:20px;letter-spacing:.03em;margin:4px 0 14px}.lead{margin:0 auto;font-size:17.5px;max-width:720px}
.plat{margin:26px 0 4px;font-weight:700;font-size:24px;color:#fff}.plat small{display:block;font-size:14px;font-weight:500;color:#c9c5bb;margin-top:2px}
.btns{display:flex;justify-content:center;gap:12px;flex-wrap:wrap;margin-top:22px}.btn{padding:13px 24px;border-radius:12px;background:var(--gold);color:#1b1408;font-weight:700}.btn:hover{text-decoration:none;filter:brightness(1.08)}.btn.s{background:rgba(22,25,34,.85);color:var(--text);border:1px solid #4a5168}
.w{max-width:1040px;margin:0 auto;padding:0 20px}h2{font-family:Cinzel,serif;font-size:27px;color:#fff;margin:58px 0 18px;line-height:1.25}h3{margin:0 0 6px;font-size:18px;color:var(--gold)}
.how{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:30px}.how p{margin:0;color:#cfcbc1}
.num{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:38px;padding:22px 0;border-block:1px solid var(--line);text-align:center}.num b{display:block;font:700 30px/1.1 Cinzel,serif;color:var(--gold)}.num span{color:var(--dim);font-size:14px}
.shots{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.shots figure{margin:0}.shots img{width:100%;border-radius:14px;border:1px solid var(--line)}.shots figcaption{margin-top:10px;color:#cfcbc1;font-size:15px}
.heroes{display:grid;grid-template-columns:repeat(9,1fr);gap:12px}.heroes a{color:var(--text);font-size:13.5px;text-align:center}.heroes img{width:100%;aspect-ratio:1;object-fit:cover;object-position:top;border-radius:12px;border:1px solid var(--line);margin-bottom:6px}
.guides{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:0 34px}.guides a{display:block;padding:15px 0;border-top:1px solid var(--line);color:var(--text)}.guides b{display:block;color:#fff}.guides span{color:var(--dim);font-size:14.5px}
.news{list-style:none;padding:0;margin:0}.news li{padding:13px 0;border-top:1px solid var(--line)}.news time{color:var(--gold);font-size:14px;margin-right:12px}
.about{display:grid;grid-template-columns:300px 1fr;gap:34px;align-items:center;margin-top:58px}.about img{border-radius:14px}.about h2{margin:0 0 10px}
footer{text-align:center;color:var(--dim);font-size:14px;padding:28px 20px 44px;border-top:1px solid var(--line);margin-top:62px}footer a{color:var(--dim);margin:0 9px;display:inline-block;padding:4px 0}
@media(max-width:760px){.shots{grid-template-columns:repeat(3,76%);overflow-x:auto;scroll-snap-type:x mandatory;margin-right:-20px;padding-right:20px}.shots figure{scroll-snap-align:start}.heroes{grid-template-columns:repeat(3,1fr)}.num{grid-template-columns:repeat(2,1fr);gap:20px}.about{grid-template-columns:1fr}.about img{width:220px}h2{margin-top:46px;font-size:24px}}
'''
NEWS=[('29/12/2026','Modo Mundial: chefes fortes a cada 200 estados, que se desgastam a cada derrota.'),('28/12/2026','Caldeirão de poções no Feiticeiro e Melhora rápida no Ferreiro.'),('28/12/2026','O Lich Coroado passa a guardar a fase 4.10 do Campeão.'),('28/12/2026','Roletas novas, com 14 casas e as chances publicadas na wiki.')]
import json
for k,s in S.items():
    d=s['d']; old=rd(d+'index.html'); gv=re.search(r'<meta name="google-site-verification"[^>]*>',old); names=s.get('names'); links=s.get('fl'); ft=s.get('f')
    if not names: names=[B(rd(f'{d}wiki/herois/{x}.html'),'html.parser').select_one('.head h1').get_text(strip=True) for x in KEY]
    if not links:
        fo=B(old,'html.parser').find('footer').select('a'); links=[a['href'] for a in fo if 'mailto' not in a['href']]; ft=[a.get_text() for a in fo if 'mailto' not in a['href']]
    alt=''.join(f'<link rel="alternate" hreflang="{S[x]["lang"]}" href="{SITE}{S[x]["d"]}">' for x,_ in LN)+f'<link rel="alternate" hreflang="x-default" href="{SITE}en/">'
    ld=json.dumps({"@context":"https://schema.org","@type":"VideoGame","name":"Guild Hero Idle","url":SITE+d,"genre":["RPG","Idle"],"gamePlatform":["Android"],"operatingSystem":"Android","inLanguage":["pt","en","es","zh","ja"],"description":s['desc'],"image":SITE+"img/capa.jpg","publisher":{"@type":"Organization","name":"LC Interactive"}},ensure_ascii=False)
    h=f'''<!DOCTYPE html><html lang="{s['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{s['title']}</title>{gv.group(0) if gv else ''}
<meta name="description" content="{s['desc']}"><link rel="canonical" href="{SITE}{d}">{alt}
<meta property="og:title" content="Guild Hero Idle"><meta property="og:description" content="{s['desc']}"><meta property="og:image" content="{SITE}img/capa.jpg"><meta property="og:url" content="{SITE}{d}">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png"><link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<script type="application/ld+json">{ld}</script><meta name="google-adsense-account" content="ca-pub-6090890277287095"><style>{css}</style></head><body>
<header class="hero"><nav class="top">{' '.join(f'<a href="/{S[x]["d"]}"{" class=on" if x==k else ""}>{n}</a>' for x,n in LN)}</nav>
<div class="in"><h1 style="margin:0"><img class="logo" src="/wiki/img/logo.webp" alt="Guild Hero Idle"></h1><div class="tag">{s['tag']}</div><p class="lead">{s['lead']}</p>
<div class="plat">{s['a']}<small>{s['i']}</small></div>
<div class="btns">{f'<a class="btn" href="/wiki/guias/">{s["b1"]}</a><a class="btn s" href="/wiki/">{s["b2"]}</a>' if s['b1'] else f'<a class="btn" href="/{d}wiki/">{s["b2"]}</a>'}</div></div></header>
<main class="w"><h2>{s['how']}</h2><div class="how">{''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in s['hw'])}</div>
<div class="num">{''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in s['num'])}</div>
<h2>{s['sh']}</h2><div class="shots">{''.join(f'<figure><img src="/img/jogo-{i}.webp" width="540" height="748" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for i,c in zip(('chefes','regioes','quadrinhos'),s['caps']))}</div>
<h2>{s['he']}</h2><div class="heroes">{''.join(f'<a href="/{d}wiki/herois/{x}.html"><img src="/wiki/img/hero_{x}.webp" alt="" loading="lazy">{nm}</a>' for x,nm in zip(KEY,names))}</div>
'''
    if k=='pt':
        h+='<h2>Guias para começar bem</h2><div class="guides">'+''.join(f'<a href="/wiki/guias/{x}.html"><b>{by[x][1]}</b><span>{by[x][2]}</span></a>' for x in('primeiras-horas','montar-party','ordem-das-runas','chefes-das-regioes','mascotes-qual-usar','rotina-diaria'))+'</div><p><a href="/wiki/guias/">Ver os '+str(len(GU))+' guias</a></p>'
        h+='<h2>Novidades</h2><ul class="news">'+''.join(f'<li><time>{a}</time>{b}</li>' for a,b in NEWS)+'</ul>'
    h+=f'''<section class="about"><img src="/img/guilda.webp" width="760" height="760" alt="" loading="lazy"><div><h2>{s['ab']}</h2><p>{s['abt']}</p><p><a href="mailto:support.hero@guildheroidle.com">support.hero@guildheroidle.com</a></p>{'<p><a href="/sobre.html">Sobre o jogo e contato</a></p>' if k=='pt' else ''}</div></section></main>
<footer>Guild Hero Idle · {s["credito"]}<br>{''.join(f'<a href="{a}">{b}</a>' for a,b in zip(links,ft))}</footer></body></html>
'''
    wr(d+'index.html',h)
# ---- sobre
h=rd('index.html'); a=h.index('<header class="hero">'); z=h.index('<footer>')
so='''<header style="border-bottom:1px solid var(--line)"><div class="w" style="display:flex;align-items:center;justify-content:space-between;padding-block:14px"><a href="/"><img src="/wiki/img/logo.webp" alt="Guild Hero Idle" style="width:150px"></a><a href="/wiki/">Wiki</a></div></header>
<main class="w" style="max-width:760px"><h2 style="font-size:32px">Sobre o Guild Hero Idle</h2>
<p>Guild Hero Idle é um RPG idle de fantasia feito por <b>lcvianna</b>, de forma independente. A ideia é simples: um jogo de guilda que cabe na rotina de quem tem pouco tempo, mas que ainda pede decisão de verdade sobre party, equipamento e o que melhorar primeiro.</p>
<h3 style="margin-top:30px">No que a gente acredita</h3>
<ul><li><b>Chances à vista.</b> Tudo o que é sorteado tem a probabilidade publicada na <a href="/wiki/">wiki</a>, tirada das mesmas tabelas que o jogo usa.</li><li><b>Dá para jogar sem pagar.</b> A loja é opcional, e sete dos nove heróis vêm de jogar ou assistir a vídeos.</li><li><b>Seu tempo conta.</b> Os heróis lutam e a cidade trabalha com o jogo fechado.</li></ul>
<h3 style="margin-top:30px">Onde jogar</h3><p>Somente para Android. <span style="color:var(--dim);font-size:14.5px">Em breve para iOS.</span></p>
<h3 style="margin-top:30px">Contato</h3><p>Dúvidas, ideias ou problemas: <a href="mailto:support.hero@guildheroidle.com">support.hero@guildheroidle.com</a>. Se for um erro no jogo, conte o que aconteceu, em que tela e o modelo do celular.</p><p>Achou algo errado na wiki ou nos guias? Escreva também: os números mudam a cada atualização, e a gente corrige.</p></main>
'''
h=h[:a]+so+h[z:]; h=re.sub(r'<title>.*?</title>','<title>Sobre e contato – Guild Hero Idle</title>',h); h=re.sub(r'<link rel="alternate"[^>]*>','',h); h=h.replace(f'<link rel="canonical" href="{SITE}">',f'<link rel="canonical" href="{SITE}sobre.html">').replace('<meta property="og:url" content="'+SITE+'">','<meta property="og:url" content="'+SITE+'sobre.html">'); h=re.sub(r'<script type="application/ld\+json">.*?</script>','',h); h=re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*','\\1Quem faz o Guild Hero Idle, no que acreditamos e como falar com a gente.',h); wr('sobre.html',h)
# ---- mapa do site
out=[]
for f in sorted(glob.glob(R+'**/*.html',recursive=True)):
    p=f[len(R):]
    if p.startswith('_i18n') or 'name="robots" content="noindex"' in open(f,encoding='utf-8').read(): continue
    out.append(f'<url><loc>{SITE}{re.sub("index.html$","",p)}</loc><lastmod>2027-01-01</lastmod></url>')
wr('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+'\n'.join(out)+'\n</urlset>\n'); print('no mapa',len(out))
