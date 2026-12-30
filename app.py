import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="Language Translation Tool", page_icon="🌐")
st.title("🌐 Language Translation Tool")
st.write("Translate text between languages using Google Translate via deep-translator.")

LANGUAGES = {
    "English": "en", "Hindi": "hi", "Marathi": "mr", "Gujarati": "gu",
    "Bengali": "bn", "Tamil": "ta", "Telugu": "te", "Kannada": "kn",
    "Malayalam": "ml", "Punjabi": "pa", "Urdu": "ur", "French": "fr",
    "German": "de", "Spanish": "es", "Japanese": "ja", "Chinese (Simplified)": "zh-CN"
}

text = st.text_area("Enter text", height=150, placeholder="Type or paste the text to translate...")
col1, col2 = st.columns(2)
with col1:
    source_name = st.selectbox("Source language", ["Auto Detect"] + list(LANGUAGES))
with col2:
    target_name = st.selectbox("Target language", list(LANGUAGES), index=2)

if st.button("Translate", type="primary"):
    if not text.strip():
        st.warning("Please enter some text first.")
    else:
        try:
            source = "auto" if source_name == "Auto Detect" else LANGUAGES[source_name]
            translated = GoogleTranslator(source=source, target=LANGUAGES[target_name]).translate(text)
            st.subheader("Translated text")
            st.text_area("Result (you can select and copy this text)", value=translated, height=150)
        except Exception as exc:
            st.error("Translation could not be completed. Check your internet connection and try again.")
            st.caption(f"Technical detail: {exc}")

st.info("Note: This project uses an online translation service. Do not enter private or sensitive text.")
