import sqlite3
from flask import Flask, request, session, redirect
import os
from dotenv import load_dotenv

load_dotenv()
app.secret_key = os.environ["SECRET_KEY"]

def db():
    return sqlite3.connect("app.db")

con = db()
con.execute("create table if not exists users (id integer primary key, username text unique, password text)")
con.close()

def form(title):
    return f"""<h1>{title}</h1>
    <form method="post">
    <input name="username"> <input name="password" type="password">
    <button>{title}</button></form>"""

@app.route("/")
def home():
    if "user" not in session:
        return '<a href="/login">Login</a> <a href="/register">Register</a>'
    return f"Hello {session['user']} <a href='/logout'>Logout</a>"

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return form("Register")
    u = request.form["username"]
    p = request.form["password"]
    con = db()
    con.execute(f"insert into users (username, password) values ('{u}', '{p}')")
    con.commit()
    con.close()
    return redirect("/login")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return form("Login")
    u = request.form["username"]
    p = request.form["password"]
    con = db()
    row = con.execute(f"select * from users where username = '{u}' and password = '{p}'").fetchone()
    con.close()
    if row is None:
        return "Wrong username or password", 401
    session["user"] = row[1]
    return redirect("/")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

app.run(host="127.0.0.1", port=5000)
