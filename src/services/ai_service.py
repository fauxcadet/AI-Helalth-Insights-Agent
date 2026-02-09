import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

from rag.knowledge_base import KnowledgeBase

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


# -------------------------------------------------
# 🚀 LOAD KB ONLY ONCE (VERY IMPORTANT FOR SPEED)
# -------------------------------------------------
@st.cache_resource
def load_kb():
    return KnowledgeBase()


kb = load_kb()


# -------------------------------------------------
# ANALYSIS FUNCTION (HYBRID RAG)
# -------------------------------------------------
def analyze_report(lab_data: dict) -> str:

    if not lab_data:
        return "No lab values detected."

    # -------------------------
    # Build retrieval query
    # -------------------------
    query = " ".join(lab_data.keys())

    # -------------------------
    # Retrieve medical knowledge
    # -------------------------
    knowledge = kb.search(query, k=3)

    # -------------------------
    # Prompt with grounding
    # -------------------------
    prompt = f"""
You are a clinical laboratory assistant.

Use ONLY the provided clinical references to explain results.

Structured lab values:
{lab_data}

Clinical knowledge:
{knowledge}

Tasks:
1. Identify abnormal values
2. Explain causes using the clinical knowledge
3. Suggest precautions
4. Keep language simple
5. Do NOT hallucinate

Answer clearly.
"""

    # -------------------------
    # LLM call
    # -------------------------
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1,
    )

    return response.choices[0].message.content
