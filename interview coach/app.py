import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    st.error("❌ GROQ_API_KEY not found in .env file")
    st.stop()

client = Groq(api_key=API_KEY)

def generate_questions(language, difficulty, num_questions):

    prompt = f"""
You are an expert technical interviewer and career coach.

Generate interview preparation content.

Language: {language}
Difficulty: {difficulty}

IMPORTANT:
- Generate EXACTLY {num_questions} Technical Questions with answers
- Generate EXACTLY {num_questions} Behavioral Questions with answers

FORMAT:

1. Technical Questions:
Q1...
A1...
Q2...
A2...
...

2. Behavioral Questions:
Q1...
A1...
Q2...
A2...
...

Rules:
- Keep answers interview-ready and concise
- Match difficulty level properly
- Ensure clarity and structure
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
st.set_page_config(page_title="AI Interview Coach", page_icon="🎯")
st.title("🎯 AI Interview Preparation Coach")
st.write("Generate structured interview questions + answers for ANY programming language")
language = st.text_input(
    "Enter Programming Language",
    placeholder="e.g. Python, Java, C++, Go, Rust, Kotlin..."
)
difficulty = st.selectbox(
    "Select Difficulty",
    ["Easy", "Medium", "Hard"]
)
num_questions = st.number_input(
    "Number of Questions (per section)",
    min_value=1,
    max_value=20,
    value=5,
    step=1
)
if st.button("Generate Interview Set 🚀"):

    if not language.strip():
        st.warning("⚠️ Please enter a programming language")
    else:
        with st.spinner("Generating interview content..."):
            result = generate_questions(language, difficulty, num_questions)

        st.subheader("📚 Interview Questions & Answers")
        st.write(result)

        st.download_button(
            "⬇ Download",
            result,
            file_name=f"{language}_{difficulty}_interview.txt"
        )