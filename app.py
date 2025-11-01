from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return "<h1>Flask працює!</h1>"

if __name__ == "__main__":
    app.run(port=3000, debug=True)
