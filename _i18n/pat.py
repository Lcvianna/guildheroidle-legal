import json,re
L={}
for l in ['en','es','ja','zh']:
    d={}
    for line in open(f'/mnt/user-data/uploads/GuildHeroIdle/Assets/_Project/Resources/Loc/{l}.txt',encoding='utf-8'):
        if '\t' in line:
            a,b=line.rstrip('\n').split('\t',1); d[a]=b
    L[l]=d
ul=json.load(open('/tmp/wl/uniq.json'))
NAMES={}
c0={l:json.load(open(f'/tmp/wl/u_{l}_00.json')) for l in L}
for i in range(56,72):
    NAMES[ul[i][0]]={l:c0[l][str(i)] for l in L}
NAMES['Fada']={'en':'Fairy','es':'Hada','ja':'妖精','zh':'仙子'}
def name(n,l):
    if n in NAMES: return NAMES[n][l]
    if n in L['en']: return L[l][n]
    return None
STAT={'Vida':('HP','Vida','HP','生命'),'Ataque':('Attack','Ataque','攻撃','攻击'),'Defesa':('Defense','Defensa','防御','防御'),'Ouro':('Gold','Oro','ゴールド','金币'),'EXP':('EXP','EXP','EXP','EXP'),'Cura':('Healing','Cura','回復','治疗'),'Veneno':('Poison','Veneno','毒','毒素'),'Espinhos':('Thorns','Espinas','棘','荆棘'),'Esquiva':('Dodge','Esquiva','回避','闪避'),'Regeneração':('Regeneration','Regeneración','再生','再生'),'Dano elemental':('Elemental damage','Daño elemental','属性ダメージ','元素伤害'),'Dano crítico':('Crit damage','Daño crítico','クリティカルダメージ','暴击伤害'),'Chance de crítico':('Crit chance','Probabilidad de crítico','クリティカル率','暴击几率'),'Velocidade de ataque':('Attack speed','Velocidad de ataque','攻撃速度','攻击速度'),'Roubo de vida':('Lifesteal','Robo de vida','ライフスティール','生命偷取'),'Recarga das habilidades':('Skill cooldown','Recarga de las habilidades','スキルのクールダウン','技能冷却'),'Todas as resistências':('All resistances','Todas las resistencias','全耐性','全抗性')}
LI={'en':0,'es':1,'ja':2,'zh':3}
def num(v,l): 
    v=v if l=='es' else re.sub(r'(\d),(\d)',r'\1.\2',v)
    if l in('ja','zh'): v=v.replace('/s','/秒').replace(' pts','pt' if l=='ja' else '点')
    return v
WIKI={'en':'Guild Hero Idle Wiki','es':'Wiki Guild Hero Idle','ja':'Guild Hero Idle Wiki','zh':'Guild Hero Idle Wiki'}
COL={'en':('Collections','Pets'),'es':('Colecciones','Mascotas'),'ja':('コレクション','ペット'),'zh':('收藏','宠物')}
def gen(t,l):
    m=re.fullmatch(r'(.+) – Wiki Guild Hero Idle',t)
    if m and name(m.group(1),l): return name(m.group(1),l)+' – '+WIKI[l]
    m=re.fullmatch(r'⟦1⟧Wiki⟦2⟧⟦3⟧/⟦4⟧Coleções⟦5⟧/⟦6⟧⟦7⟧Mascotes⟦8⟧⟦9⟧/⟦10⟧⟦11⟧(.+)⟦12⟧',t)
    if m and name(m.group(1),l): return '⟦1⟧Wiki⟦2⟧⟦3⟧/⟦4⟧%s⟦5⟧/⟦6⟧⟦7⟧%s⟦8⟧⟦9⟧/⟦10⟧⟦11⟧%s⟦12⟧'%(COL[l]+(name(m.group(1),l),))
    m=re.fullmatch(r'(.+?) ⟦1⟧([+−][\d,]+(?:%|%/s| pts))⟦2⟧',t)
    if m and m.group(1) in STAT: return STAT[m.group(1)][LI[l]]+' ⟦1⟧'+num(m.group(2),l)+'⟦2⟧'
    m=re.fullmatch(r'⟦1⟧O que faz:⟦2⟧ \+([\d,]+)% de (.+?) da party \(dobra na versão brilhante\)\. Vale enquanto ele for o mascote ativo\.',t)
    if m:
        st=m.group(2); st=st[0].upper()+st[1:]
        if st in STAT:
            s=STAT[st][LI[l]]; n=num(m.group(1),l)
            return {'en':f'⟦1⟧What it does:⟦2⟧ +{n}% party {s} (doubles in the shining version). Works while it is the active pet.',
                    'es':f'⟦1⟧Qué hace:⟦2⟧ +{n}% de {s} del grupo (se duplica en la versión brillante). Funciona mientras sea la mascota activa.',
                    'ja':f'⟦1⟧効果：⟦2⟧ パーティの{s} +{n}%（シャイニング版は2倍）。アクティブなペットにしている間有効。',
                    'zh':f'⟦1⟧效果：⟦2⟧ 队伍{s} +{n}%（闪光版翻倍）。作为出战宠物时生效。'}[l]
    return None
