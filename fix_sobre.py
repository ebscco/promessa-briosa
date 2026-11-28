import re

with open('public/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

novo_sobre = """
<h2>Sobre Nos</h2>
<h2 style="font-size:32px;margin:6px 0 12px">Feito no Algarve, para o Algarve</h2>
<div class="card">
<p>A <b>Promessa Briosa, Lda</b> e uma empresa algarvia especializada em energia solar, com sede na Fuseta, Olhao. Trabalhamos com clientes residenciais e empresariais em todo o Algarve, do projeto a instalacao e acompanhamento.</p>
<p>A nossa missao e simples: ajudar familias e empresas a reduzir a conta da luz, com energia limpa, sistemas bem dimensionados e um trabalho bem feito, do inicio ao fim.</p>
<p><b>O que nos distingue:</b><br>
✓ Projeto a medida, sem solucoes de catalogo<br>
✓ Equipamentos de marcas de confianca, com garantia<br>
✓ Instalacao propria, limpa e segura<br>
✓ Acompanhamento apos a instalacao</p>
</div>
"""

padrao = r'<h2>Feito no Algarve.*?(?=<h2>Sol do Algarve)'
html_novo, n = re.subn(padrao, novo_sobre, html, flags=re.DOTALL)

with open('public/index.html', 'w', encoding='utf-8') as f:
    f.write(html_novo)

print(f"Feito! {n}")
