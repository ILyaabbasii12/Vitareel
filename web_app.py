
from flask import Flask, render_template, request, redirect
from core_db import cur

app = Flask(__name__)

@app.route("/")
def dashboard():
    users = cur.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    receipts = cur.execute("SELECT COUNT(*) FROM receipts").fetchone()[0]

    return render_template("dashboard.html", users=users, receipts=receipts)

@app.route("/users")
def users():
    data = cur.execute("SELECT * FROM users").fetchall()
    return render_template("users.html", users=data)

@app.route("/receipts")
def receipts():
    data = cur.execute("SELECT * FROM receipts").fetchall()
    return render_template("receipts.html", receipts=data)
