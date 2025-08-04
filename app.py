import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from pipeline import RAGPipeline
import streamlit as st

st.set_page_config(page_title="RAG Chatbot", layout="wide")
st.title("📄🔍 RAG Chatbot")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

query = st.chat_input("Ask something about your document...")
if query:
    rag_pipeline = RAGPipeline()
    response = rag_pipeline.run(query)

    st.session_state.chat_history.append(("user", query))
    st.session_state.chat_history.append(("bot", response))

for role, msg in st.session_state.chat_history:
    if role == "user":
        st.markdown(f"👤 **You**: {msg}")
    else:
        st.markdown(f"🤖 **Bot**: {msg}")
