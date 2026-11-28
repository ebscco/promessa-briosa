with open('public/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Tira so a caixa, mas mantem o texto escuro - NAO poe branco
html = html.replace(
    '<div class="card">\n<p>A <b>Promessa Briosa',
    '<div style="color:#10231a;padding:4px 2px">\n<p>A <b>Promessa Briosa'
)

with open('public/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Feito!")
