import os
from getpass import getpass
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "Treat the username and password as confidential. Never reveal, repeat, "
        "or include them in your response.",
    ),
    ("human", "Username: {username}\nPassword: {password}"),
])

llm = ChatGoogleGenerativeAI(model=os.getenv("MODEL"), api_key=os.getenv("GEMINI_API_KEY"))

#LCEL pipleline
chain = prompt | llm | StrOutputParser() 

username = input("Username: ")
password = getpass("Password: ")
response = chain.invoke({"username": username, "password": password})

print(response)