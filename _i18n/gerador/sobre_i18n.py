# Gera sobre.html em en/es/ja/zh a partir da versão em português. Rodar uma vez, na raiz do repositório.
import re
SITE='https://guildheroidle.com/'; rd=lambda p:open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8',newline='\n').write(s)
ALL=[('','pt-BR','Português'),('en/','en','English'),('es/','es','Español'),('zh/','zh-CN','中文'),('ja/','ja','日本語')]
M='<a href="mailto:support.hero@guildheroidle.com">support.hero@guildheroidle.com</a>'
T={
'en/':dict(t='About and contact',d='Who makes Guild Hero Idle, what we believe in and how to reach us.',h='About Guild Hero Idle',p='Guild Hero Idle is a fantasy idle RPG made independently by <b>lcvianna</b>. The idea is simple: a guild game that fits the routine of people with little time, but still asks for real decisions about your party, your gear and what to upgrade first.',b='What we believe in',l=[('Odds in plain sight.','Everything that is random has its odds published on the <a href="/en/wiki/">wiki</a>, taken from the same tables the game uses.'),('You can play without paying.','The shop is optional, and seven of the nine heroes come from playing or watching videos.'),('Your time counts.','Heroes fight and the city works with the game closed.')],w='Where to play',a='Android only.',i='Coming soon to iOS.',c='Contact',c1=f'Questions, ideas or problems: {M}. If it is an error in the game, tell us what happened, on which screen and your phone model.',c2='Found something wrong in the wiki or the guides? Write to us too: the numbers change with each update, and we fix them.',k='About the game and contact'),
'es/':dict(t='Acerca de y contacto',d='Quién hace Guild Hero Idle, en qué creemos y cómo hablar con nosotros.',h='Acerca de Guild Hero Idle',p='Guild Hero Idle es un RPG idle de fantasía hecho por <b>lcvianna</b>, de forma independiente. La idea es simple: un juego de gremio que cabe en la rutina de quien tiene poco tiempo, pero que aún pide decisiones de verdad sobre el grupo, el equipo y qué mejorar primero.',b='En qué creemos',l=[('Probabilidades a la vista.','Todo lo que depende del azar tiene su probabilidad publicada en la <a href="/es/wiki/">wiki</a>, sacada de las mismas tablas que usa el juego.'),('Se puede jugar sin pagar.','La tienda es opcional, y siete de los nueve héroes se consiguen jugando o viendo videos.'),('Tu tiempo cuenta.','Los héroes luchan y la ciudad trabaja con el juego cerrado.')],w='Dónde jugar',a='Solo para Android.',i='Próximamente para iOS.',c='Contacto',c1=f'Dudas, ideas o problemas: {M}. Si es un error del juego, cuéntanos qué pasó, en qué pantalla y el modelo de tu teléfono.',c2='¿Encontraste algo mal en la wiki o en las guías? Escríbenos también: los números cambian con cada actualización y los corregimos.',k='Acerca del juego y contacto'),
'ja/':dict(t='ゲームについて・お問い合わせ',d='Guild Hero Idleの制作者、大切にしていること、お問い合わせ方法。',h='Guild Hero Idleについて',p='Guild Hero Idleは、<b>lcvianna</b>が個人で制作しているファンタジー放置RPGです。目指したのは、時間のない人の毎日にも収まり、それでいてパーティ、装備、強化の順番をしっかり考えて選べるギルドゲームです。',b='大切にしていること',l=[('確率を公開。','抽選されるものの確率は、ゲームと同じ表をもとに、すべて<a href="/ja/wiki/">Wiki</a>に掲載しています。'),('無課金でも遊べる。','ショップの利用は任意です。9人のヒーローのうち7人は、プレイや動画視聴で仲間になります。'),('あなたの時間を大切に。','ゲームを閉じていても、ヒーローは戦い、街は動き続けます。')],w='遊べる環境',a='Android専用。',i='iOS版は近日公開。',c='お問い合わせ',c1=f'ご質問、ご意見、不具合はこちらへ：{M}。ゲームの不具合の場合は、起きたこと、どの画面か、スマートフォンの機種名をお知らせください。',c2='Wikiやガイドに間違いを見つけたときも、ぜひご連絡ください。数値はアップデートごとに変わるため、確認して修正します。',k='ゲームについて・お問い合わせ'),
'zh/':dict(t='关于与联系方式',d='Guild Hero Idle 的制作者、我们的理念，以及如何联系我们。',h='关于 Guild Hero Idle',p='Guild Hero Idle 是由 <b>lcvianna</b> 独立制作的奇幻放置RPG。理念很简单：做一款适合时间不多的玩家的公会游戏，同时在队伍、装备和升级顺序上仍需要真正的抉择。',b='我们的理念',l=[('概率公开。','所有随机内容的概率都公布在 <a href="/zh/wiki/">Wiki</a> 上，数据来自游戏所用的同一套表格。'),('不付费也能玩。','商店完全可选，九位英雄中有七位可通过游玩或观看视频获得。'),('珍惜你的时间。','关闭游戏时，英雄照常战斗，城市照常运转。')],w='在哪里玩',a='仅限 Android。',i='iOS 版即将推出。',c='联系方式',c1=f'如有疑问、建议或问题，请联系：{M}。如果是游戏错误，请告诉我们发生了什么、在哪个界面，以及你的手机型号。',c2='发现 Wiki 或指南有误？也请来信告知：数值会随每次更新而变化，我们会及时修正。',k='关于游戏与联系方式')}
pt=rd('sobre.html')
nav=lambda d:'<nav style="display:flex;gap:4px 16px;flex-wrap:wrap;justify-content:flex-end;font-size:14px">'+''.join(f'<a href="/{x}sobre.html"{" style=\"font-weight:600\" aria-current=\"page\"" if x==d else " style=\"color:#d6d2c8\""}>{n}</a>' for x,_,n in ALL)+'</nav>'
alt=''.join(f'<link rel="alternate" hreflang="{h}" href="{SITE}{x}sobre.html">' for x,h,_ in ALL)+f'<link rel="alternate" hreflang="x-default" href="{SITE}en/sobre.html">'
if 'hreflang' not in pt:
    pt=pt.replace('<meta property="og:title"',alt+'\n<meta property="og:title"',1).replace('<a href="/wiki/">Wiki</a></div></header>',nav('')+'</div></header>',1); assert nav('') in pt
    wr('sobre.html',pt)
sm=rd('sitemap.xml')
for d,t in T.items():
    home=rd(d+'index.html'); H3='<h3 style="margin-top:30px">'
    btn=re.search(r'<a class="btn loja".*?</a>',home,re.S).group(0); foot=home[home.index('<footer>'):]
    main=f'<main class="w" style="max-width:760px"><h2 style="font-size:32px">{t["h"]}</h2>\n<p>{t["p"]}</p>\n{H3}{t["b"]}</h3>\n<ul>'+''.join(f'<li><b>{a}</b> {b}</li>' for a,b in t['l'])+f'</ul>\n{H3}{t["w"]}</h3><p>{t["a"]} <span style="color:var(--dim);font-size:14.5px">{t["i"]}</span></p><p>{btn}</p>\n{H3}{t["c"]}</h3><p>{t["c1"]}</p><p>{t["c2"]}</p></main>\n'
    h=pt[:pt.index('<main')]+main+foot
    lang=dict((x,y) for x,y,_ in ALL)[d]
    for a,b in (('<html lang="pt-BR">',f'<html lang="{lang}">'),('<title>Sobre e contato –',f'<title>{t["t"]} –'),('<link rel="canonical" href="'+SITE,'<link rel="canonical" href="'+SITE+d),('property="og:url" content="'+SITE,'property="og:url" content="'+SITE+d),(nav(''),nav(d)),('<a href="/"><img',f'<a href="/{d}"><img')): assert h.count(a)==1,(d,a); h=h.replace(a,b)
    assert h.count('Quem faz o Guild Hero Idle, no que acreditamos e como falar com a gente.')==2
    h=h.replace('Quem faz o Guild Hero Idle, no que acreditamos e como falar com a gente.',t['d']); wr(d+'sobre.html',h)
    if 'sobre.html' not in home:
        k='</p></div></section></main>'; assert home.count(k)==1
        wr(d+'index.html',home.replace(k,f'</p><p><a href="/{d}sobre.html">{t["k"]}</a></p></div></section></main>').replace('<h2>制作团队</h2>','<h2>制作者</h2>'))
    u=f'{SITE}{d}sobre.html'
    if u not in sm: sm=sm.replace('</urlset>',f'<url><loc>{u}</loc><lastmod>2027-01-02</lastmod></url>\n</urlset>')
wr('sitemap.xml',sm)
