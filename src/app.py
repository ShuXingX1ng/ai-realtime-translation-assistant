from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
CORS(app)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/translate", methods=["POST"])
def translate():
    data = request.get_json()
    text = data.get("text", "")

    if not text.strip():
        return jsonify({"translation": ""})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a real-time lecture translation assistant. Translate English into natural Chinese. Keep technical terms accurate.",
            },
            {
                "role": "user",
                "content": text,
            },
        ],
        temperature=0.2,
    )

    translation = response.choices[0].message.content
    return jsonify({"translation": translation})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
