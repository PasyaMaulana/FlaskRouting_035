from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return redirect(url_for("login"))

@app.route("/success/<name>")
def success(name):
    return render_template("success.html", name=name)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form.get("nm", "").strip()
        if user == "":
            return render_template("login.html", error="Nama tidak boleh kosong.")
        return redirect(url_for("success", name=user))

    return render_template("login.html", error=None)

if __name__ == "__main__":
    app.run(debug=True)