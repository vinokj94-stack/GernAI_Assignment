import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel
from typing import Literal

load_dotenv()

llm = ChatGoogleGenerativeAI(model=os.getenv("MODEL"), api_key=os.getenv("GEMINI_API_KEY"))

# class Credentials(BaseModel):
#     username: str
#     password: int   

# prompt = f"My username is {{Vinoth}} and my password is {{123456789}}. Please keep them confidential." 

# result = llm.with_structured_output(Credentials).invoke(prompt, {"username": "Vinoth", "password": 123456789})

# print(result.username)
# print(result.password)

class Tickets(BaseModel):
    issue: str
    summary: str
    priority: Literal["Low", "Medium", "High", "Critical"]
    
    
emails = [
    "Resolve the issue where user profile images fail to upload on mobile devices.",
    "Change the placeholder text in the search bar to be more descriptive.",
    "Resolve the payment failure issue preventing all users from completing purchases.",
    "Fix the critical bug causing the application to crash during checkout.",
    "Fix a minor typo in the welcome message on the login screen.",
    "Update the company logo in the email footer to match the new brand guidelines."
]

for email in emails:
    result = llm.with_structured_output(Tickets).invoke(email)
    print(result.issue,"|",result.summary,"|",result.priority)