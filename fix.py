with open('public/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1 - Visita
html = html.replace(
    "Vemos o telhado e o consumo.",
    "Visitamos a tua casa ou empresa no Algarve, vemos o telhado, a orientacao e o sombreamento, e analisamos a tua fatura da luz para perceber o teu consumo real. Visita sem compromisso."
)

# 2 - Projeto
html = html.replace(
    "Desenhamos o sistema certo.",
    "Desenhamos o sistema certo para ti: numero de paineis, inversor e bateria, se fizer sentido. Recebes uma proposta clara com producao estimada, poupanca por mes e preco final, sem surpresas."
)

# 3 - Instalacao
html = html.replace(
    "Instalamos em 1-2 dias.",
    "Instalamos em 1-2 dias, com equipa propria, instalacao limpa e segura. Tratamos da legalizacao e da ligacao a rede, tu nao tens de tratar de papelada nenhuma."
)

# 4 - Monitorizacao
html = html.replace(
    "Acompanhamos a producao.",
    "Depois de instalado, acompanhamos a producao pelo telemovel contigo. Ves quanto estas a produzir e a poupar, e se houver algum problema, nos tratamos."
)

with open('public/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Feito! Textos substituidos.")
