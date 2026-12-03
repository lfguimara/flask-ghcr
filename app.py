from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify(mensagem="Olá! Aplicação Flask rodando em um container Docker publicado no GHCR.")


@app.route("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
