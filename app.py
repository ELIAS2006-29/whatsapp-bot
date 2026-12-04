
import os
from flask import Flask, request

app = Flask(__name__)

VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "")


@app.route("/", methods=["GET"])
def inicio():
    return "Servidor del bot activo", 200


@app.route("/webhook", methods=["GET"])
def verificar():
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return challenge, 200

    return "Verificacion fallida", 403


@app.route("/webhook", methods=["POST"])
def recibir_mensaje():
    datos = request.get_json(silent=True) or {}

    print("Mensaje recibido:")
    print(datos)

    return "EVENT_RECEIVED", 200
