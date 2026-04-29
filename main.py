from flask import Flask, render_template, request
from transformers import pipeline

app = Flask(__name__)

sentiment_analyzer = pipeline("sentiment-analysis", model = "blanchefort/rubert-base-cased-sentiment")

@app.route("/", methods = ["GET", "POST"])
def index():
    recommendation = ""
    user_text = ""

    if request.method == "POST":    
        user_text = request.form["message"]

        result = sentiment_analyzer(user_text)[0]
        label = result["label"]
        score = result["score"]
        print(result)

        if label == "POSITIVE":
            recommendation = "Не грусти"
        elif label == "NEGATIVE":
            recommendation = "У тебя все хорошо"
        else:
            recommendation = "Ок"

    return render_template("index.html", recommendation = recommendation, user_text = user_text)

@app.route("/submit", methods = ["POST"])
def submit():
    user_message = request.form.get("message", "")

    if not user_message.strip():
        reply = "Ты дебил"
    else:
        reply = "Я получил твое сообщение"
    
    return render_template("result.html", user_message = user_message, reply = reply)

if __name__ == "__main__":
    app.run(debug=True)