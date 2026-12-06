import os
from flask import Flask, jsonify, request

app = Flask(__name__)

DOCUMENTOS = [
    {"id": 1, "titulo": "Manual de Procedimientos Internos", "categoria": "Normativa", "version": "2.1"},
    {"id": 2, "titulo": "Política de Seguridad de la Información", "categoria": "Seguridad", "version": "1.4"},
    {"id": 3, "titulo": "Guía de Solicitudes de Soporte TI", "categoria": "Operaciones", "version": "3.0"},
    {"id": 4, "titulo": "Protocolo de Respaldo y Continuidad", "categoria": "Seguridad", "version": "1.2"},
]

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "servicio": "api-catalogo"}), 200

@app.route("/api/documentos", methods=["GET"])
def obtener_documentos():
    categoria = request.args.get("categoria")
    if categoria:
        filtrados = [d for d in DOCUMENTOS if d["categoria"].lower() == categoria.lower()]
        return jsonify({"total": len(filtrados), "documentos": filtrados}), 200
    return jsonify({"total": len(DOCUMENTOS), "documentos": DOCUMENTOS}), 200

if __name__ == "__main__":
    puerto = int(os.getenv("API_PORT", 5000))
    app.run(host="0.0.0.0", port=puerto)