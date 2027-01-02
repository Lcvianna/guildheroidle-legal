import re
T={'':('Em breve na Google Play','Baixar na Google Play'),'en/':('Coming soon to Google Play','Get it on Google Play'),'es/':('Próximamente en Google Play','Descargar en Google Play'),'ja/':('Google Playで近日公開','Google Playでダウンロード'),'zh/':('即将登陆 Google Play','前往 Google Play 下载')}
IC='<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 11l5 5 5-5M5 20h14"/></svg>'
CSS='.loja{display:inline-flex;align-items:center;gap:10px}.loja[aria-disabled]{background:rgba(22,25,34,.85);color:var(--gold);border:1px solid var(--gold);cursor:default}.loja[aria-disabled]:hover{filter:none}\n</style>'
bt=lambda a,b:f'<a class="btn loja" aria-disabled="true" data-baixar="{b}">{IC}<span>{a}</span></a>'
for d,(a,b) in T.items():
    p=d+'index.html'; s=open(p,encoding='utf-8').read(); assert 'loja.js' not in s
    i=s.index('<div class="btns">'); j=s.index('</div>',i); blk=s[i:j].replace('class="btn"','class="btn s"')
    s=s[:i]+f'<div class="btns" style="margin-bottom:-8px">{bt(a,b)}</div>'+blk+s[j:]
    s=s.replace('</style>',CSS,1).replace('</body>','<script src="/loja.js"></script></body>',1); open(p,'w',encoding='utf-8',newline='\n').write(s)
p='sobre.html'; s=open(p,encoding='utf-8').read(); k='Em breve para iOS.</span></p>'; assert s.count(k)==1
s=s.replace(k,k+'<p>'+bt(*T[''])+'</p>').replace('</style>',CSS,1).replace('</body>','<script src="/loja.js"></script></body>',1); open(p,'w',encoding='utf-8',newline='\n').write(s)
