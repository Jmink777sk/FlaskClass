from flask import Flask
import random

app = Flask(__name__)

facts_list = ["Según un estudio de 2019, más del 60% de las personas responden a mensajes de trabajo en sus smartphones en los 15 minutos siguientes a salir del trabajo.", "Las redes sociales tienen aspectos positivos y negativos, y debemos ser conscientes de ambos cuando utilicemos estas plataformas", "El estudio de la dependencia tecnológica es una de las áreas más relevantes de la investigación científica moderna.", "Una forma de combatir la dependencia tecnológica es buscar actividades que aporten placer y mejoren el estado de ánimo", "La mayoría de las personas que sufren adicción tecnológica experimentan un fuerte estrés cuando se encuentran fuera del área de cobertura de la red o no pueden utilizar sus dispositivos", "Según un estudio realizado en 2018, más del 50% de las personas de entre 18 y 34 años se consideran dependientes de sus smartphones."]
coin = ["Cara", "Cruz"]

@app.route("/")
def hello_world():
    return '<h1>Hello, World!</h1>  <a href="/facts">¡Ver un dato aleatorio!</a>'

@app.route("/facts")
def random_facts():
    return f'<p>{random.choice(facts_list)}</p>'

@app.route("/lolazo")
def lolazo():
    return f'<p>{random.choice(coin)}</p>'

app.run(debug=True)
