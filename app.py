from flask import Flask, render_template, request
from engine.calculo_porta import calcular_porta_fixo_bandeira

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/configurar", methods=["POST"])
def configurar():

    altura = int(request.form["altura"])
    largura = int(request.form["largura"])
    tipo = request.form["tipo_projeto"]

    return render_template(
        "configuracao.html",
        altura=altura,
        largura=largura,
        tipo=tipo
    )


@app.route("/projeto", methods=["POST"])
def projeto():

    altura = int(request.form["altura"])
    largura = int(request.form["largura"])
    tipo = request.form["tipo"]

    largura_porta = int(request.form.get("largura_porta",900))
    altura_bandeira = int(request.form.get("altura_bandeira",0))

    pecas = []

    if tipo == "porta_2fixos_bandeira":

        pecas = calcular_porta_fixo_bandeira(
            altura,
            largura,
            largura_porta,
            altura_bandeira
        )

    return render_template(
        "projeto.html",
        pecas=pecas,
        altura=altura,
        largura=largura
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5000,debug=True)