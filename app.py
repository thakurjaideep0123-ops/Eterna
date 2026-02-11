from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    name = request.form.get("name")
    message = request.form.get("message")
    return render_template("page.html", name=name, message=message)

if __name__ == "__main__":
    app.run()
