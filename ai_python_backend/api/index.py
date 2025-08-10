# app.py
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from a .env file
load_dotenv()

# Initialize the Flask application
app = Flask(__name__)

# --- IMPORTANT ---
# This enables Cross-Origin Resource Sharing (CORS) for your app,
# allowing your frontend (running on a different address) to communicate with this backend.
CORS(app)

# --- SECURELY GET API KEY ---
# It's best practice to store your API key in an environment variable.
# The key is retrieved from the .env file you will create.
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    # This error will be shown in your backend terminal if the key is not found.
    raise ValueError("OpenAI API key not found. Make sure to set it in your .env file.")

# Initialize the OpenAI client with the API key
client = OpenAI(api_key=api_key)

# --- DEFINE THE API ENDPOINT ---
# We're creating a route at '/api/ask'. The frontend will send its requests here.
# We specify `methods=['POST']` because the frontend will send data to us.
@app.route("/api/ask", methods=['POST'])
def handle_ask():
    """
    Handles the request from the frontend, calls the OpenAI API,
    and returns the AI's response.
    """
    try:
        # 1. Get the data sent from the frontend
        data = request.get_json()
        age = data.get('age')
        grade = data.get('grade')
        subject = data.get('subject')
        question = data.get('question')

        # Basic validation to ensure all required data is present
        if not all([age, grade, subject, question]):
            return jsonify({"error": "Missing required fields"}), 400

        # 2. Construct the detailed prompt for the AI
        system_prompt = (
            f"You are an expert and friendly AI tutor. Your student is {age} years old and is in grade {grade}. "
            f"Your task is to answer questions about the subject of '{subject}'. "
            "Explain concepts clearly, simply, and in a way that is perfectly tailored for a "
            f"{age}-year-old in grade {grade}. Use simple language, analogies they can understand, "
            "and keep the tone encouraging and positive."
        )
        user_question = f"Question: '{question}'"

        # 3. Call the OpenAI API
        chat_completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_question},
            ]
        )

        # 4. Extract the AI's response and send it back to the frontend
        ai_response = chat_completion.choices[0].message.content
        return jsonify({"answer": ai_response})

    except Exception as e:
        # If any error occurs, log it to the terminal and send a generic error message
        print(f"An error occurred: {e}")
        return jsonify({"error": "An internal server error occurred"}), 500

# This allows the script to be run directly.
# The if __name__ == "__main__": block has been removed.
# Vercel will handle running the app.
