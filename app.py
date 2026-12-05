from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def inicio():
    return "¡Mi aplicación Python funciona correctamente!"

@app.route("/saludo")
def saludo():
    return jsonify({"mensaje": "Bienvenido a mi aplicación web", "estado": "correcto"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
