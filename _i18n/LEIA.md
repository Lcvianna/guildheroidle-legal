# Tradução da wiki (en/es/ja/zh)

Ferramentas e memória de tradução usadas para gerar /en/wiki, /es/wiki, /ja/wiki e /zh/wiki a partir de /wiki (PT).
Pasta com "_" no início: o GitHub Pages (Jekyll) não publica.

- seg.py: extrai os segmentos de texto das páginas.
- build.py: gera as páginas traduzidas e o seletor de idioma (precisa dos arquivos Loc do jogo).
- final_*.json: traduções por segmento (índice de uniq.json).

Quando uma página PT mudar, os segmentos novos precisam ser traduzidos e o build rodado de novo.
- extra.json: traduções feitas à mão para segmentos novos (texto PT exato → en/es/ja/zh). O build usa antes de tudo. Para uma página mudada: rodar translate_page só nela (ver build.py).
