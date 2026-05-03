from flask import Flask, request, jsonify
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from llm import explain_sentiment

app = Flask(__name__)
analyzer = SentimentIntensityAnalyzer()

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    text = data.get("text")

    score = analyzer.polarity_scores(text)

    if score["compound"] >= 0.05:
        sentiment = "Positive"
    elif score["compound"] <= -0.05:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    explanation = explain_sentiment(text, sentiment, score)

    return jsonify({
        "text": text,
        "sentiment": sentiment,
        "score": score,
        "explanation": explanation
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)