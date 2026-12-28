"""
Step-by-step process:
1. Import the operating-system, environment-variable, and LangChain Gemini packages.
2. Load environment variables from the local .env file.
3. Read GEMINI_API_KEY and stop with a clear error if it is missing.
4. Create a ChatGoogleGenerativeAI model configured with a model name, temperature, and 10-second timeout.
5. Send a email-writing prompt to Gemini and print the generated response and usage metadata.
6. Handle common configuration, timeout, and connection errors.
7. Print a completion message regardless of whether the request succeeds.
"""

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


try:
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing from the .env file.")

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.1-flash-lite",
        temperature=0.7,
        api_key=api_key,
        request_timeout=10
    )

    result = llm.invoke("Write a email for a job application for a software engineer position at a tech company.")
    print(result.text)
    print(result.usage_metadata)

except ValueError as error:
    print(f"Configuration or input error: {error}")

except TimeoutError as error:
    print(f"AI request timed out: {error}")

except ConnectionError as error:
    print(f"Connection error: Could not connect to Gemini: {error}")

finally:
    print("Gemini AI request process finished.")