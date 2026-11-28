with open('public/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Da espaco a grelha toda - 20px entre caixas
html = html.replace(
    '.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}',
    '.grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-bottom:20px}'
)

# Garante que a caixa do Sol nao fica colada a de cima
html = html.replace(
    '<h2>Sol do Algarve',
    '<div style="margin-top:20px"></div><h2>Sol do Algarve'
)

with open('public/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Feito! Espaco corrigido.")
