with open('public/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Tira a <div class="card"> do Sobre Nos, deixa so o texto
html = html.replace(
    '<div class="card">\n<p>A <b>Promessa Briosa',
    '<div style="color:#fff">\n<p>A <b>Promessa Briosa'
)

# Se ainda houver o fecho dessa caixa logo a seguir, tira tambem
# Nao mexemos nas outras caixas

with open('public/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Feito! Caixa removida.")
