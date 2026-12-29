from Backend_Project import agent
import streamlit as st

GEMINI_API_KEY = st.sidebar.text_input("Enter Gemini API Key", type="password")

if not GEMINI_API_KEY:
    st.info("Please add your Gemini API key to continue.")
    st.stop()

st.write("Welcome! Ask a question or upload a document to begin.")

st.title("AI Tutor QA")

uploaded_file = st.file_uploader(
    "Upload a file",
    type=["txt", "pdf", "docx", "csv"],
)

if uploaded_file is not None:
    st.caption(f"Uploaded: {uploaded_file.name}")

question = st.chat_input("Ask me anything.....")

if "history" not in st.session_state:
    st.session_state.history = [] 

if question:
    st.chat_message("user").write(question)
    answer = agent(st.session_state.history, question)
    st.chat_message("assistant").write(answer)2287