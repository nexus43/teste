from flask import Flask, request, send_file

app = Flask(__name__)

@app.route("/")
def inicio():
    return send_file("index.html")

@app.route("/login", methods=["POST"])
def login():

    usuario = request.form.get("usuario")
    senha = request.form.get("senha")

    if usuario == "":
        return "Preencha todos os campos!"

    # SUA VALIDAÇÃO AQUI

    return "Dados recebidos!"

if __name__ == "__main__":
    app.run(debug=True)
