with open('public/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# A tabela que fizemos estava 1fr 1fr (2 colunas), muda para 1fr (1 coluna)
html = html.replace(
    'display:grid;grid-template-columns:1fr 1fr;gap:12px',
    'display:grid;grid-template-columns:1fr;gap:10px'
)

with open('public/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Feito! Agora e 1 coluna.")
