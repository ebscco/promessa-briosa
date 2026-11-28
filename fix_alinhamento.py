with open('public/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. "O que nos distingue" maior - 19px em vez de normal
html = html.replace(
    '<b>O que nos distingue:</b>',
    '<b style="font-size:19px;display:block;margin:14px 0 8px">O que nos distingue:</b>'
)
html = html.replace(
    '<b>O que nos distingue',
    '<b style="font-size:19px;display:block;margin:14px 0 8px">O que nos distingue'
)

# 2. Corrigir alinhamento - tirar os &nbsp; que estao a desalinhar tudo
html = html.replace('&nbsp;', ' ')
html = html.replace('&nbsp', ' ')

# 3. Dar espaco entre cada linha da lista para nao ficar colado
# Isto mete cada ✓ com margem em baixo
html = html.replace(
    '<p>✓',
    '<p style="margin:8px 0">✓'
)

with open('public/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Feito! Alinhamento corrigido.")
