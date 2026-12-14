
from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)

# Demo secret key. Change this before deployment.
app.secret_key = "change-this-to-a-random-secret"

@app.route("/")
def home():
    if "username" in session:
        return f"""
        <h1>Login Successful!</h1>
        <h2>Welcome {session['username']}</h2>
        <a href='/logout'>Logout</a>
        """
    return render_template("login.html", message=None)

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    # Demo credentials only
    if username == "admin" and password == "admin123":
        session["username"] = username
        return redirect("/")

    return render_template(
        "login.html",
        message="Invalid username or password!"
    )

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

