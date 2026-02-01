from flask import Flask, render_template, request, jsonify
from groq import Groq
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Initialize Groq client with API key from .env
client = Groq(api_key=os.getenv('GROQ_API_KEY'))

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        user_msg = data.get("message")
        
        if not user_msg:
            return jsonify({"error": "No message provided"}), 400
        
        print(f"User: {user_msg}")
        
        # Call Groq API with Llama model
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": user_msg,
                }
            ],
            model="llama-3.3-70b-versatile",  # Fast & smart model
            temperature=0.7,
            max_tokens=1024,
        )
        
        # Extract the reply
        reply = chat_completion.choices[0].message.content
        print(f"Bot: {reply}")
        
        return jsonify({"reply": reply})
        
    except Exception as e:
        print(f"ERROR: {e}")
        return jsonify({"error": "Something went wrong. Please try again."}), 500

if __name__ == "__main__":
    app.run(debug=True)