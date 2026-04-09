from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "123"

def conectar():
    return sqlite3.connect("database.db")

@app.route("/")
def home():
    return redirect("/login")

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        email = request.form["email"]
        senha = request.form["senha"]

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM usuarios WHERE email=? AND senha=?",
            (email, senha)
        )

        usuario = cursor.fetchone()

        if usuario:
            session["usuario"] = email
            return redirect("/dashboard")
        else:
            return "Login inválido"

    return render_template("login.html")


@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():

    if request.method == "POST":
        nome = request.form["nome"]
        email = request.form["email"]
        senha = request.form["senha"]

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO usuarios (nome,email,senha) VALUES (?,?,?)",
            (nome, email, senha)
        )

        conn.commit()

        return redirect("/login")

    return render_template("cadastro.html")


@app.route("/dashboard")
def dashboard():

    if "usuario" not in session:
        return redirect("/login")

    return render_template("dashboard.html")


@app.route("/produtos", methods=["GET", "POST"])
def produtos():

    if request.method == "POST":
        nome = request.form["nome"]
        preco = request.form["preco"]

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO produtos (nome,preco) VALUES (?,?)",
            (nome, preco)
        )

        conn.commit()

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()

    return render_template("produtos.html", produtos=produtos)


@app.route("/suporte", methods=["GET", "POST"])
def suporte():

    if request.method == "POST":
        cliente = request.form["cliente"]
        problema = request.form["problema"]

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO chamados (cliente,problema) VALUES (?,?)",
            (cliente, problema)
        )

        conn.commit()

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM chamados")
    chamados = cursor.fetchall()

    return render_template("suporte.html", chamados=chamados)


app.run(debug=True)