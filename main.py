import streamlit as st
import os
import re
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import LLMChain

# Load .env
load_dotenv()

# Get API key from environment
GOOGLE_API_KEY = os.getenv("GEMINI_API_KEY")
if not GOOGLE_API_KEY:
    st.error("❌ GEMINI_API_KEY not found. Please set it in your .env file or Render env vars.")
else:
    os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY

# Load Gemini model
llm = ChatGoogleGenerativeAI(
    model="models/gemini-1.5-flash",
    temperature=0.8
)

# UI setup
st.set_page_config(page_title="Global Tongue", page_icon="💰")
st.title("🌍 Global Tongue – Smart Content Translator ✨")

# Language selectors
col1, col2 = st.columns(2)
with col1:
    input_language = st.selectbox("Translate from:", [
        "English", "Hindi", "Japanese", "French", "German",
        "Spanish", "Chinese", "Arabic", "Korean", "Russian",
        "Portuguese", "Italian", "Turkish", "Bengali", "Urdu"
    ])
with col2:
    output_language = st.selectbox("Translate to:", [
        "English", "Hindi", "Japanese", "French", "German",
        "Spanish", "Chinese", "Arabic", "Korean", "Russian",
        "Portuguese", "Italian", "Turkish", "Bengali", "Urdu"
    ])

# Text input
content_lang = st.text_area("📝 Enter text to translate:", height=150)

# Translate button
if st.button("🌐 Translate Now"):
    if not content_lang.strip():
        st.warning("Please enter some text to translate.")
    else:
        input_template = """
Translate the following text strictly from {input_language} to {output_language}.
Do not include any transliteration, explanation, or phonetic representation.
Only return the translated text in the target language script.

Text: "{content_lang}"
"""
        prompt = PromptTemplate(
            input_variables=["input_language", "output_language", "content_lang"],
            template=input_template,
        )

        chain = LLMChain(llm=llm, prompt=prompt)
        result = chain.run({
            "input_language": input_language,
            "output_language": output_language,
            "content_lang": content_lang
        })

        # Remove any (phonetic) parts
        cleaned_result = re.sub(r"\s*\([^)]*\)", "", result).strip()

        # Output
        st.markdown("### 📄 Translated Output")
        st.success(cleaned_result)
