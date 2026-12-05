from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/login", methods=["POST"])
def login():

    usuario = request.form.get("usuario")
    senha = request.form.get("senha")

    # ESCREVA SUA VALIDAÇÃO AQUI

    return "Dados recebidos!"

if __name__ == "__main__":
    app.run(debug=True)
