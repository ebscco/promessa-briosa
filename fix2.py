import re

with open('public/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

novo_texto = """
<h2 style="color:#fff;margin:28px 0 14px">Como funciona</h2>
<div class="card">
<p><b>E simples.</b> Primeiro visitamos a tua casa ou empresa no Algarve para ver o telhado, a orientacao e o sombreamento, e analisamos a tua fatura da luz para perceber o teu consumo real. A visita e sem compromisso.</p>
<p>Depois desenhamos o sistema certo para ti, com o numero de paineis, inversor e bateria, se fizer sentido, e enviamos-te uma proposta clara com a producao estimada, a poupanca por mes e o preco final, sem surpresas.</p>
<p>Quando aprovas, instalamos em 1 a 2 dias, com equipa propria, de forma limpa e segura, e tratamos de toda a legalizacao e ligacao a rede, sem teres de tratar de papelada nenhuma.</p>
<p>Depois de instalado, acompanhamos a producao contigo pelo telemovel. Ves quanto estas a produzir e a poupar, e se houver algum problema, nos tratamos.</p>
</div>
"""

# Substitui tudo entre "Como funciona" e "Projetos" pelo novo texto
padrao = r'<h2[^>]*>Como funciona</h2>.*?(?=<h2>Projetos</h2>)'
html_novo, n = re.subn(padrao, novo_texto, html, flags=re.DOTALL)

with open('public/index.html', 'w', encoding='utf-8') as f:
    f.write(html_novo)

print(f"Feito! Substituicoes: {n}")
