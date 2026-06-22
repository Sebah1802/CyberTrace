from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    return render_template(
        "home.html"
    )

@app.route("/briefing")
def briefing():

    return render_template(
        "briefing.html"
    )

@app.route("/evidence")
def evidence():
    return render_template("evidence.html")


@app.route("/email")
def email():
    return render_template("email.html")


@app.route("/laptop")
def laptop():
    return render_template("laptop.html")


@app.route("/browser")
def browser():
    return render_template("browser.html")

@app.route("/attachment")
def attachment():
    return render_template("attachment.html")

if __name__ == "__main__":

    app.run(
        debug=True
    )

