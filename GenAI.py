"""
Gemini API usage example.

Requirements:
    pip install python-dotenv google-genai

Environment variables:
    GEMINI_API_KEY: API key used to authenticate with Gemini.
    MODEL: Gemini model name, for example "gemini-2.5-flash".

Run:
    python "D:\\AI API Key\\GenAI.py"

Enter a prompt when requested. The script sends one response to the prompt
and then asks a grounded question using the supplied context.
"""
from pydantic import BaseModel
# Provides access to operating-system environment variables.
import os
# Loads variable definitions from a local .env file.
from dotenv import load_dotenv
# Imports the Google Gemini API client library.
from google import genai

# Read environment variables from a .env file into the process environment.
load_dotenv()

# Create an authenticated Gemini client using the configured API key.
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Ask the user to enter a question or instruction for Gemini.
prompt = input("Enter your prompt: ")

# Send the user's prompt to the configured Gemini model.
response = client.models.generate_content(
    # Select the model name stored in the MODEL environment variable.
    model=os.getenv("MODEL"),
    # Use the user's entered text as the content to generate an answer for.
    contents=prompt
)

# A previously optional print statement showing the direct response.
# print("\nAI:" , response.text)


# Define a reusable helper that sends a question to Gemini and returns text.
def ask_gemini(question):
    # Generate a response using the configured model and the supplied question.
    response = client.models.generate_content(model=os.getenv("MODEL"), contents=question)
    # Return only the generated text from the API response.
    return response.text

# A previously optional example call for asking about France.
# print(ask_gemini("What is the capital of France?"))

# Display a label before the grounded-answer section.
print("\n: Next prompt")

# Store the source text that must be used for the grounded answer.
context = "Paris is the capital of France. It is known for its art, fashion, and culture."

# Define a helper that adds grounding instructions and context to a question.
def ask_grounded(question, context):
    # Ask Gemini to answer from context and say "I don't know" when unavailable.
    return ask_gemini(f"Answer the following question in a grounded manner. If not found, say 'I don't know'. \n"
                      # Include the supplied context and the user's question in the prompt.
                      f"Context: {context} \n Question: {question}")

# Ask whether Chennai is a capital, grounded against the Paris-only context.
print(ask_grounded("What is the capital of Chennai?", context))
