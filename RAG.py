import os
from dotenv import load_dotenv
#load the pdf and .text files
from langchain_community.document_loaders import PyPDFLoader, TextLoader
# help to split the text
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
#help to store chunks sentence in vector store
from langchain_community.vectorstores import FAISS




load_dotenv()

