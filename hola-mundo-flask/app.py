from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hola Mundo desde Python con GitHub Actions y Render!</h1>"

@app.route("/saludo")
def saludo():
    return "<h1>Bienvenido a Docker!</h1>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
