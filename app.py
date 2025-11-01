from flask import Flask, render_template, request, redirect
from datetime import datetime
import json
import os


app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/message", methods=["GET", "POST"])
def message():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        message_text = request.form.get("message", "").strip()
        timestamp = str(datetime.now())

        data_path = os.path.join("storage", "data.json")

        # Зчитуємо існуючі дані або створюємо новий словник
        if os.path.exists(data_path):
            with open(data_path, "r", encoding="utf-8") as f:
                try:
                    data = json.load(f)
                except json.JSONDecodeError:
                    data = {}
        else:
            data = {}

        # Додаємо новий запис
        data[timestamp] = {"username": username, "message": message_text}

        with open(data_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        # Після успішної відправки — редірект на сторінку читання
        return redirect("/read")

    return render_template("message.html")

@app.route("/read")
def read_messages():
    data_path = os.path.join("storage", "data.json")
    if not os.path.exists(data_path):
        messages = {}
    else:
        with open(data_path, "r", encoding="utf-8") as f:
            try:
                messages = json.load(f)
            except json.JSONDecodeError:
                messages = {}

    return render_template("read.html", messages=messages)

@app.errorhandler(404)
def not_found(error):
    return render_template("error.html"), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)

