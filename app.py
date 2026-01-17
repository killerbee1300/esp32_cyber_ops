from flask import Flask, request, session, redirect, render_template, send_from_directory
from passlib.hash import bcrypt
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "devkey")

# --- Personal password hash ---
OWNER_HASH = "$2b$12$XXXXXXXXXXXXXXXXXXXXXXXXXXXXX"  # Replace with your hash

# --- Protect routes ---
def protect():
    if not session.get("auth"):
        return redirect("/login")

# --- Routes ---
@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        pwd = request.form.get("password")
        if bcrypt.verify(pwd, OWNER_HASH):
            session["auth"] = True
            return redirect('/dashboard')
        return render_template("login.html", err="ACCESS DENIED")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

@app.route("/dashboard")
def dashboard():
    p = protect()
    if p: return p
    return render_template("dashboard.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
