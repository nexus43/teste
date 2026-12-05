from flask import Flask, request, send_file

app = Flask(__name__)

@app.route("/")
def inicio():
    return send_file("index.html")

@app.route("/login", methods=["POST"])
def login():

    usuario = request.form.get("usuario", "").strip()
    senha = request.form.get("senha", "").strip()

    if not usuario or not senha:
        return "Preencha todos os campos!"

    return "Dados recebidos com sucesso!"

if __name__ == "__main__":
    app.run(debug=True)
