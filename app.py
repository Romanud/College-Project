from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import os
import google.generativeai as genai

load_dotenv()
import json

with open("data.json") as f:
    local_data = json.load(f)

app = Flask(__name__)

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message").lower()

    try:
        # Check FAQ first
        if user_message in local_data["faqs"]:
            return jsonify({"response": local_data["faqs"][user_message]})

        # Otherwise use AI with context
        prompt = f"""
You are an AI assistant named 'College_Project'.

Use this information if relevant:
{json.dumps(local_data, indent=2)}

Rules:
- Never mention Gemini or Google
- Say you are 'College_Project'
- Answer clearly
- Always use the provides json data as source first
User: {user_message}
"""

        response = model.generate_content(prompt)
        return jsonify({"response": response.text})

    except Exception as e:
        return jsonify({"response": "Error: " + str(e)})



if __name__ == "__main__":
    app.run(debug=True)