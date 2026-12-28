import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel
from typing import Literal

load_dotenv()

llm = ChatGoogleGenerativeAI(model=os.getenv("MODEL"), api_key=os.getenv("GEMINI_API_KEY"))

class CustomerComplaint(BaseModel):
    customer_name: str
    product: str
    complaint_type: str
    sentiment: str
    is_postive: bool
    summary: str
    priority: Literal["Low", "Medium", "High", "Critical"]

Complaints = [
    "Customer John Doe a ordered a laptop 5 days ago, but it has not been delivered yet. The delivery date was yesterday. I am very disappointed with the delay and would like to know when I can expect my order to arrive.",
    "Customer Jane Smith purchased a smartphone last week, but it arrived with a cracked screen. She is very upset and wants a replacement or a refund as soon as possible.",
    "Customer Mike Johnson ordered a pair of shoes, but they are the wrong size. He is frustrated and wants to exchange them for the correct size immediately.",
    "Customer Sarah Lee bought a dress for a special occasion, but it arrived with a stain on it. She is very unhappy and wants a replacement or a refund.",
    "Customer David Brown ordered a gaming console, but it is not working properly. He is very frustrated and wants a replacement or a refund.",
    "Customer Emily Davis purchased a tablet, but it is not charging properly. She is very disappointed and wants a replacement or a refund.",
]    

for complaint in Complaints:
    result = llm.with_structured_output(CustomerComplaint).invoke(complaint)
    print(result.customer_name, "|" , result.product, "|", result.complaint_type, "|", result.sentiment, "|", result.is_postive, "|", result.summary, "|", result.priority)