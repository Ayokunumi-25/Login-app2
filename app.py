from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import re, os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-change-in-production")

users = {}

def validate_username(u):
    if len(u) < 3:  return "Username must be at least 3 characters."
    if len(u) > 20: return "Username must be 20 characters or fewer."
    if not re.match(r"^[a-zA-Z0-9_]+$", u): return "Letters, numbers and underscores only."
    return None

def validate_password(p):
    if len(p) < 6:  return "Password must be at least 6 characters."
    if len(p) > 64: return "Password must be 64 characters or fewer."
    return None

@app.route("/")
def index():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if "username" in session:
        return redirect(url_for("dashboard"))
    errors, form_data = {}, {"username": ""}
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        form_data["username"] = username
        if not username: errors["username"] = "Please enter your username."
        if not password: errors["password"] = "Please enter your password."
        if not errors:
            hashed = users.get(username)
            if not hashed or not check_password_hash(hashed, password):
                errors["general"] = "Invalid username or password."
            else:
                session["username"] = username
                flash(f"Welcome back, {username}!", "success")
                return redirect(url_for("dashboard"))
    return render_template("login.html", errors=errors, form_data=form_data)

@app.route("/register", methods=["GET", "POST"])
def register():
    if "username" in session:
        return redirect(url_for("dashboard"))
    errors, form_data = {}, {"username": ""}
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        confirm  = request.form.get("confirm_password", "")
        form_data["username"] = username
        err = validate_username(username)
        if err: errors["username"] = err
        err = validate_password(password)
        if err: errors["password"] = err
        elif password != confirm: errors["confirm_password"] = "Passwords do not match."
        if not errors and username in users:
            errors["username"] = "Username already taken."
        if not errors:
            users[username] = generate_password_hash(password)
            flash("Account created! Please log in.", "success")
            return redirect(url_for("login"))
    return render_template("register.html", errors=errors, form_data=form_data)

@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        flash("Please log in first.", "error")
        return redirect(url_for("login"))
    return render_template("dashboard.html", username=session["username"])

@app.route("/logout")
def logout():
    session.clear()
    flash("You've been logged out.", "success")
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
