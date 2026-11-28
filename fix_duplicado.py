with open('public/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Corrige "O que nos distingue"
html = html.replace("✓ Projeto à medida, sem soluções de catálogo", "✓ Visita e orçamento sem compromisso")
html = html.replace("✓ Equipamentos de marcas de confiança, com garantia", "✓ Equipamentos certificados, com garantia")
html = html.replace("✓ Instalação própria, limpa e segura", "✓ Instalação própria, limpa e segura")
html = html.replace("✓ Acompanhamento após a instalação", "✓ Tratamos da legalização por ti")

# 2. Corrige "Sol do Algarve" - era aqui que repetia tudo
html = html.replace("✓ Projeto à medida", "✓ Conta da luz mais baixa, desde o primeiro mês")
html = html.replace("✓ Instalacao limpa em 1-2 dias", "✓ Mais independência da rede elétrica")
html = html.replace("✓ Instalação limpa em 1-2 dias", "✓ Mais independência da rede elétrica")
html = html.replace("✓ Monitorizacao", "✓ Casa valorizada, com energia limpa")
html = html.replace("✓ Monitorização", "✓ Casa valorizada, com energia limpa")
html = html.replace("✓ Garantia e acompanhamento", "✓ Produção controlada no telemóvel")

with open('public/index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Feito! Sem repeticoes.")
