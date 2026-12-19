
import os
from google import genai
from dotenv import load_dotenv

# Load API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)


def generate_reply(email, tone, length):

    prompt = f"""
    You are an intelligent AI Email Reply Assistant.

    Read the received email and generate an appropriate reply.

    Received Email:
    {email}

    Reply Tone: {tone}
    Reply Length: {length}

    Instructions:
    - Understand the meaning of the received email.
    - Write a relevant and natural reply.
    - Follow the selected tone.
    - Follow the selected length.
    - Use a suitable greeting and closing.
    - Do not invent facts or commitments.
    - Return only the email reply.
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"Error generating reply: {e}"
