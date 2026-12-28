from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("ChatBot"),
    model=os.getenv("MODEL1")
)

result = llm.invoke("Do you remember my name")

# print(result.content)
print(result.text)