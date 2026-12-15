from flask import Flask, jsonify, request

ALUNO_ID = "1433"
SERVICO = f"api-aluno-{ALUNO_ID}"
TAG = f"aluno-{ALUNO_ID}"

app = Flask(__name__)


@app.after_request
def incluir_identificacao(response):
    response.headers["X-Service"] = SERVICO
    response.headers["X-Tag"] = TAG
    return response


@app.get("/health")
def health():
    return jsonify(status="ok", servico=SERVICO, tag=TAG), 200


@app.put("/devices/<device_id>")
def atualizar_device(device_id):
    payload = request.get_json(silent=True) or {}

    if not isinstance(payload, dict) or not payload.get("nome"):
        return jsonify(
            erro="campo obrigatorio ausente: nome",
            device_id=device_id,
            servico=SERVICO,
            tag=TAG,
        ), 400

    return jsonify(
        status="atualizado",
        device_id=device_id,
        nome=payload["nome"],
        servico=SERVICO,
        tag=TAG,
    ), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080)
