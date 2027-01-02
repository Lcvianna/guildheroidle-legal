# Gera excluir-conta.html (5 idiomas na mesma página, com âncoras #pt #en #es #ja #zh). Rodar na raiz do repositório.
p='excluir-conta.html'; old=open(p,encoding='utf-8').read()
F='https://script.google.com/macros/s/AKfycbythehGcbGWG7I177hc9bJ6blI3RJpIePzwDd5H8yl6PlS_3bfF9iRORxbYliVHTG6CAw/exec'; assert F in old
E='<a href="mailto:support.hero@guildheroidle.com"><b>support.hero@guildheroidle.com</b></a>'
A=lambda t:f'<a href="{F}"><b>{t}</b></a>'
LN=[('pt','Português'),('en','English'),('es','Español'),('zh','中文'),('ja','日本語')]
T={
'pt':('pt-BR','Excluir conta e dados','Desenvolvedor: lcvianna · Última atualização: 2 de janeiro de 2027',('privacidade.html','Política de Privacidade','termos.html','Termos de Uso'),
 'Esta página explica como pedir a exclusão da sua conta do jogo <b>Guild Hero Idle</b> e dos dados ligados a ela.',[
 ('Pelo jogo (na hora)','ol',['Abra o jogo e vá em <b>Configurações → Conta</b> (com a conta conectada).','Toque em <b>Excluir minha conta</b>, digite o código de confirmação e toque em <b>Excluir conta</b>.','A conta e o progresso na nuvem são apagados na mesma hora.']),
 ('Pelo site (formulário automático)','ol',['Copie o código da conta no jogo: em <b>Configurações → Conta → Código da conta</b>, toque em <b>Copiar</b>.',f'Abra o {A("formulário de exclusão")} e digite seu e-mail e o código.','Clique no link de confirmação que chega no seu e-mail (vale 48 horas). A conta e o progresso na nuvem são apagados e você recebe um aviso por e-mail.']),
 ('Por e-mail (sem o código)','ol',[f'Envie um e-mail para {E} com o assunto <b>“Excluir conta – Guild Hero Idle”</b>.','Informe o <b>código da conta</b> (se ainda tiver acesso ao jogo) ou a forma de login que você usou (Google, Apple ou e-mail) e o e-mail dessa conta.','Podemos responder pedindo uma confirmação, para ter certeza de que o pedido é do dono da conta.','A exclusão é feita em até <b>15 dias</b>, e avisamos por e-mail quando terminar.']),
 ('O que é apagado','ul',['Sua conta de jogador (identificador de jogador no Unity Player Accounts).','O save na nuvem: heróis, itens, fases, moedas e demais progresso guardado no Unity Cloud Save.','Mensagens que você enviou por “Reportar um erro” (Configurações → Ajuda), se pedir.']),
 ('O que é mantido','ul',['Os registros de compra ficam com o Google Play ou a App Store, conforme as regras dessas lojas. Não guardamos cópia deles depois da exclusão.','Os dados guardados no seu aparelho continuam lá até você desinstalar o jogo.','Não mantemos nenhum outro dado nem período de armazenamento extra depois da exclusão.'])],
 '<b>Atenção:</b> a exclusão não pode ser desfeita. Moedas e progresso da conta são perdidos.'),
'en':('en','Delete account and data','Developer: lcvianna · Last updated: January 2, 2027',('en/privacy.html','Privacy Policy','en/termos.html','Terms of Use'),
 'This page explains how to request deletion of your <b>Guild Hero Idle</b> account and the data linked to it.',[
 ('In the game (immediately)','ol',['Open the game and go to <b>Settings → Account</b> (signed in).','Tap <b>Delete my account</b>, type the confirmation code and tap <b>Delete account</b>.','The account and cloud progress are deleted right away.']),
 ('On the website (automatic form)','ol',['Copy your account code in the game: in <b>Settings → Account → Account code</b>, tap <b>Copy</b>.',f'Open the {A("deletion form")} and enter your email and the code.','Click the confirmation link sent to your email (valid for 48 hours). The account and cloud progress are deleted and you get an email notice.']),
 ('By email (without the code)','ol',[f'Email {E} with the subject <b>“Delete account – Guild Hero Idle”</b>.',"Include your <b>account code</b> (if you still have access to the game) or the sign-in method you used (Google, Apple or email) and that account's email address.",'We may reply asking for confirmation, to make sure the request comes from the account owner.','Deletion is completed within <b>15 days</b>, and we will email you when it is done.']),
 ('What is deleted','ul',['Your player account (player identifier in Unity Player Accounts).','Your cloud save: heroes, items, stages, coins and other progress stored in Unity Cloud Save.','Messages you sent through “Report a bug” (Settings → Help), if you ask.']),
 ('What is kept','ul',["Purchase records stay with Google Play or the App Store, under those stores' rules. We keep no copy after deletion.",'Data stored on your device remains until you uninstall the game.','We keep no other data and have no extra retention period after deletion.'])],
 '<b>Note:</b> deletion cannot be undone. Coins and account progress are lost.'),
'es':('es','Eliminar cuenta y datos','Desarrollador: lcvianna · Última actualización: 2 de enero de 2027',('es/privacy.html','Política de Privacidad','es/termos.html','Términos de Uso'),
 'Esta página explica cómo pedir la eliminación de tu cuenta de <b>Guild Hero Idle</b> y de los datos vinculados a ella.',[
 ('En el juego (al instante)','ol',['Abre el juego y ve a <b>Ajustes → Cuenta</b> (con la sesión iniciada).','Toca <b>Eliminar mi cuenta</b>, escribe el código de confirmación y toca <b>Eliminar cuenta</b>.','La cuenta y el progreso en la nube se borran en el momento.']),
 ('En el sitio web (formulario automático)','ol',['Copia el código de la cuenta en el juego: en <b>Ajustes → Cuenta → Código de la cuenta</b>, toca <b>Copiar</b>.',f'Abre el {A("formulario de eliminación")} y escribe tu correo y el código.','Haz clic en el enlace de confirmación que llega a tu correo (válido durante 48 horas). La cuenta y el progreso en la nube se borran y recibes un aviso por correo.']),
 ('Por correo (sin el código)','ol',[f'Envía un correo a {E} con el asunto <b>“Eliminar cuenta – Guild Hero Idle”</b>.','Indica el <b>código de la cuenta</b> (si aún tienes acceso al juego) o el método de inicio de sesión que usaste (Google, Apple o correo) y el correo de esa cuenta.','Podemos responder pidiendo una confirmación, para asegurarnos de que la solicitud es del dueño de la cuenta.','La eliminación se completa en un máximo de <b>15 días</b>, y te avisamos por correo al terminar.']),
 ('Qué se elimina','ul',['Tu cuenta de jugador (identificador de jugador en Unity Player Accounts).','La partida en la nube: héroes, objetos, fases, monedas y demás progreso guardado en Unity Cloud Save.','Los mensajes que enviaste con “Reportar un error” (Ajustes → Ayuda), si lo pides.']),
 ('Qué se conserva','ul',['Los registros de compra quedan en Google Play o la App Store, según las reglas de esas tiendas. No guardamos copia de ellos tras la eliminación.','Los datos guardados en tu dispositivo siguen ahí hasta que desinstales el juego.','No conservamos ningún otro dato ni hay un período de almacenamiento adicional tras la eliminación.'])],
 '<b>Atención:</b> la eliminación no se puede deshacer. Se pierden las monedas y el progreso de la cuenta.'),
'zh':('zh-CN','删除账号和数据','开发者：lcvianna · 最后更新：2027年1月2日',('zh/privacy.html','隐私政策','zh/termos.html','使用条款'),
 '本页说明如何申请删除你的 <b>Guild Hero Idle</b> 账号及其相关数据。',[
 ('在游戏中（立即生效）','ol',['打开游戏，进入<b>设置 → 账号</b>（需已登录）。','点击<b>删除我的账号</b>，输入确认码，然后点击<b>删除账号</b>。','账号和云端进度会立即删除。']),
 ('在网站上（自动表单）','ol',['在游戏中复制账号代码：进入<b>设置 → 账号 → 账号代码</b>，点击<b>复制</b>。',f'打开{A("删除表单")}，输入你的邮箱和代码。','点击发送到你邮箱的确认链接（48小时内有效）。账号和云端进度随即删除，你会收到邮件通知。']),
 ('通过邮件（无需代码）','ol',[f'发送邮件至 {E}，主题为<b>“删除账号 – Guild Hero Idle”</b>。','请写明<b>账号代码</b>（如果仍能进入游戏），或你使用的登录方式（Google、Apple 或邮箱）以及该账号的邮箱地址。','我们可能会回信请你确认，以确保申请来自账号所有者。','删除会在<b>15天</b>内完成，完成后我们会发邮件通知你。']),
 ('会删除的内容','ul',['你的玩家账号（Unity Player Accounts 中的玩家标识符）。','云存档：英雄、物品、关卡、货币以及保存在 Unity Cloud Save 中的其他进度。','你通过“报告错误”（设置 → 帮助）发送的消息（如你提出要求）。']),
 ('会保留的内容','ul',['购买记录由 Google Play 或 App Store 按其规则保存。删除后我们不保留任何副本。','保存在你设备上的数据会一直保留，直到你卸载游戏。','删除后，我们不保留任何其他数据，也没有额外的保存期限。'])],
 '<b>注意：</b>删除后无法恢复。账号中的货币和进度将会丢失。'),
'ja':('ja','アカウントとデータの削除','開発者：lcvianna · 最終更新：2027年1月2日',('ja/privacy.html','プライバシーポリシー','ja/termos.html','利用規約'),
 'このページでは、<b>Guild Hero Idle</b>のアカウントと関連データの削除を依頼する方法を説明します。',[
 ('ゲーム内から（すぐに削除）','ol',['ゲームを開き、<b>設定 → アカウント</b>に進みます（ログインした状態）。','<b>アカウントを削除</b>をタップし、確認コードを入力して<b>アカウント削除</b>をタップします。','アカウントとクラウドの進行状況はすぐに削除されます。']),
 ('ウェブサイトから（自動フォーム）','ol',['ゲーム内の<b>設定 → アカウント → アカウントコード</b>で<b>コピー</b>をタップし、コードをコピーします。',f'{A("削除フォーム")}を開き、メールアドレスとコードを入力します。','届いたメールの確認リンクをクリックします（48時間有効）。アカウントとクラウドの進行状況が削除され、メールでお知らせします。']),
 ('メールで（コードがない場合）','ol',[f'{E} 宛てに、件名<b>「アカウント削除 – Guild Hero Idle」</b>でメールを送ってください。','<b>アカウントコード</b>（まだゲームを開ける場合）、または使用したログイン方法（Google、Apple、メール）とそのアカウントのメールアドレスをお知らせください。','ご本人からの依頼であることを確かめるため、確認のご連絡をする場合があります。','削除は<b>15日以内</b>に完了し、終わりましたらメールでお知らせします。']),
 ('削除されるもの','ul',['プレイヤーアカウント（Unity Player Accountsのプレイヤー識別子）。','クラウドセーブ：ヒーロー、アイテム、ステージ、コインなど、Unity Cloud Saveに保存された進行状況。','「バグを報告」（設定 → ヘルプ）から送ったメッセージ（ご希望の場合）。']),
 ('残るもの','ul',['購入記録は、各ストアの規則に従ってGoogle PlayまたはApp Storeに残ります。削除後、当方では控えを保管しません。','端末に保存されたデータは、ゲームをアンインストールするまで残ります。','削除後にその他のデータを保持することはなく、追加の保存期間もありません。'])],
 '<b>ご注意：</b>削除は取り消せません。アカウントのコインと進行状況は失われます。')}
head=old[:old.index('<body>')].replace('.d{color:#777','section+section{margin-top:56px;padding-top:28px;border-top:1px solid #dccfb8}.lg{display:flex;flex-wrap:wrap;gap:4px 18px}.lg a{padding:6px 0}.d{color:#777',1) if '.lg{' not in old else old[:old.index('<body>')]
head=head.replace('font-family:Arial,Helvetica,sans-serif','font-family:Arial,Helvetica,"PingFang SC","Hiragino Sans","Noto Sans CJK SC",sans-serif').replace('<title>Excluir conta – Guild Hero Idle</title>','<title>Excluir conta / Delete account – Guild Hero Idle</title>')
h=head+'<body>\n<div class="lg">'+''.join(f'<a href="#{k}" lang="{T[k][0]}">{n}</a>' for k,n in LN)+'</div>\n'
for k,_ in LN:
    lg,t,d,n,i,ss,w=T[k]
    h+=f'<section id="{k}" lang="{lg}">\n<h1>{t} – Guild Hero Idle</h1><div class="d">{d}</div><nav><a href="{n[0]}">{n[1]}</a> · <a href="{n[2]}">{n[3]}</a></nav>\n<p>{i}</p>\n'+''.join(f'<h2>{a}</h2>\n<{b}>'+'\n'.join(f'<li>{x}</li>' for x in c)+f'</{b}>\n' for a,b,c in ss)+f'<p>{w}</p>\n</section>\n'
open(p,'w',encoding='utf-8',newline='\n').write(h+'</body></html>\n')
