from flask import Flask
import random

app = Flask(__name__)

facts_list = [
    "Muitas pessoas sentem estresse quando ficam sem acesso à internet.",
    "Uma forma de combater a dependência tecnológica é praticar atividades que tragam prazer.",
    "As redes sociais possuem pontos positivos e negativos.",
    "Ficar muito tempo conectado pode atrapalhar o sono e a concentração."
]

@app.route("/")
def home():
    return '<h1>Dependência tecnológica</h1><a href="/random_fact">Veja um fato aleatório!</a><br><a href="/secret">Página secreta 🪙</a>'

@app.route("/random_fact")
def random_fact():
    return f'<h1>Fato aleatório</h1><p>{random.choice(facts_list)}</p>'

@app.route("/secret")
def secret():
    resultado = random.choice(["Cara", "Coroa"])
    return f"<h1>🪙 {resultado}!</h1>"

app.run(debug=True)