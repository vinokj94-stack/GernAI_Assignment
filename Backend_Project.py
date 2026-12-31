import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage, HumanMessage
# from pydantic import BaseModel
# from typing import Literal
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL_NAME"),
    api_key=os.getenv("GEMINI_API_KEY"),
)

# class CustomerComplaint(BaseModel):
#         customer_name: str
#         product_detail: str
#         summary: str
#         priority: Literal["Moderate" , "Critical" , "Low" , "High"]


# Complaints = [
#     "Hi, Iam Vicky, Yesterday I purchased one smartphone through Amazon. Today my phone was not working so I want to replace my phone",
#     "Hi, Iam Varshika, Yesterday I paid money through UPI but that payment was failed. I want my money back to my account",
#     "Hi, Iam Vinoth, Today I tried to purchase one product from online so I did the payment through the credit card but that payment was failed. Please check the card status and reason of failed",
#     "Hi, Myself John, Yesterday my debit card was stolen. please block my card"
# ]

# for complaint in Complaints:
#         result = llm.with_structured_output(CustomerComplaint).invoke(complaint)
#         print(result.customer_name, "|" , result.product_detail, "|" , result.summary, "|" , result.priority)

prompt = ChatPromptTemplate.from_messages([
        ("system" , "You are a Senior QA Engineer"),
        MessagesPlaceholder("history"),
        ("human" , "{question}")
])

chain = prompt | llm | StrOutputParser()

def agent(history , question):
    answer = chain.invoke({"history" : history, "question" : question})
    history.append(HumanMessage(question))
    history.append(AIMessage(answer))
    return answer

# if __name__ == "__main__" :
#     history = []
#     print("Bot: " , agent(history, "Hello AI, I am a Junior QA Engineer and my name is Vinoth")) 