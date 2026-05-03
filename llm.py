from groq import Groq

client = Groq(api_key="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")

def explain_sentiment(text, sentiment, score):
    prompt = f"""
    A sentiment analysis was performed on the following text:

    Text: {text}
    Detected Sentiment: {sentiment}
    VADER Scores: {score}

    Please explain clearly and briefly why this sentiment was detected.
    Focus on the key words or phrases that influenced the result.
    Keep the explanation under 5 sentences.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content