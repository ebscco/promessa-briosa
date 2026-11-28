with open('public/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# A caixa do Sobre Nos e a que tem "Feito no Algarve" - mete fundo amarelo #ffd22e
# Procuramos a div que esta antes do "Feito no Algarve"
html = html.replace(
    '<div class="card">\n<p>A <b>Promessa Briosa',
    '<div class="card" style="background:#ffd22e">\n<p>A <b>Promessa Briosa'
)

# Se ja nao tiver a <div class="card"> porque tiramos antes, tentamos a outra versao
html = html.replace(
    '<div style="color:#10231a;padding:4px 2px">\n<p>A <b>Promessa Briosa',
    '<div style="background:#ffd22e;color:#10231a;padding:18px;border-radius:20px">\n<p>A <b>Promessa Briosa'
)

with open('public/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Feito! Fundo amarelo.")
