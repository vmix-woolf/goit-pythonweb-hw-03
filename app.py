from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/message")
def message():
    return render_template("message.html")

@app.errorhandler(404)
def not_found(error):
    return render_template("error.html"), 404

if __name__ == "__main__":
    app.run(port=3000, debug=True)

