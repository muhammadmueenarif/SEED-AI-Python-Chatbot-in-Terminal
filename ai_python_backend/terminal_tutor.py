# terminal_tutor.py
import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from your .env file
load_dotenv()

# --- SECURELY GET API KEY ---
# This retrieves the key from the same .env file your web backend uses.
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    # This error will be shown if the key is not found.
    print("Error: OpenAI API key not found. Make sure it's in your .env file.")
    exit()

# Initialize the OpenAI client with the API key
try:
    client = OpenAI(api_key=api_key)
except Exception as e:
    print(f"Error initializing OpenAI client: {e}")
    exit()

def get_ai_answer(age, grade, subject, question):
    """
    Calls the OpenAI API with the user's details and question,
    and returns the AI's response.
    """
    try:
        # 1. Construct the detailed prompt for the AI
        system_prompt = (
            f"You are an expert and friendly AI tutor. Your student is {age} years old and is in grade {grade}. "
            f"Your task is to answer questions about the subject of '{subject}'. "
            "Explain concepts clearly, simply, and in a way that is perfectly tailored for a "
            f"{age}-year-old in grade {grade}. Use simple language, analogies they can understand, "
            "and keep the tone encouraging and positive."
        )
        user_question = f"Question: '{question}'"

        # 2. Call the OpenAI API
        print("\n🤖 Thinking...")
        chat_completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_question},
            ]
        )

        # 3. Extract and return the AI's response
        ai_response = chat_completion.choices[0].message.content
        return ai_response

    except Exception as e:
        return f"An error occurred while contacting the AI: {e}"

def main():
    """
    Main function to run the terminal-based tutor application.
    """
    print("--- Welcome to the Terminal AI Study Buddy! ---")
    print("Type 'exit' at any time to quit the program.")

    while True:
        try:
            # --- Get User Input ---
            age = input("\n🧑‍🎓 Please enter the student's age: ")
            if age.lower() == 'exit': break

            grade = input("📚 Please enter the student's grade: ")
            if grade.lower() == 'exit': break

            subject = input("🔬 Please enter the subject: ")
            if subject.lower() == 'exit': break

            question = input("❓ What is your question? ")
            if question.lower() == 'exit': break

            # --- Get and Print the AI's Answer ---
            answer = get_ai_answer(age, grade, subject, question)
            print("\n" + "="*20 + " AI's Answer " + "="*20)
            print(answer)
            print("="*55 + "\n")

            # --- Ask if the user wants to continue ---
            another = input("Do you want to ask another question? (yes/no): ")
            if another.lower() in ['no', 'n']:
                break # Exit the while loop if the answer is 'no' or 'n'

        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\nExiting program. Goodbye!")
            break
            
    print("\nThank you for using the AI Study Buddy. Goodbye!")


# This allows the script to be run directly.
if __name__ == "__main__":
    main()
