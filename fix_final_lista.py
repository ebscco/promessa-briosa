with open('public/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Parte onde tem "✓" a meio da linha - 2 casos
html = html.replace("baixa ✓ Mais", "baixa</p><p style=\"margin:8px 0\">✓ Mais")
html = html.replace("limpa ✓ Produção", "limpa</p><p style=\"margin:8px 0\">✓ Produção")
html = html.replace("limpa ✓ Producao", "limpa</p><p style=\"margin:8px 0\">✓ Produção")

with open('public/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Feito!")
