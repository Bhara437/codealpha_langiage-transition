import streamlit as st
from googletrans import Translator

# Create translator object
translator = Translator()

st.title("🌍 Language Translation Tool")

# Text input
text = st.text_area("Enter text to translate")

# Language options
languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "French": "fr",
    "German": "de"
}

# Dropdowns
source_lang = st.selectbox("Select Source Language", list(languages.keys()))
target_lang = st.selectbox("Select Target Language", list(languages.keys()))

# Translate button
if st.button("Translate"):
    if text:
        translated = translator.translate(
            text,
            src=languages[source_lang],
            dest=languages[target_lang]
        )
        
        st.subheader("Translated Text:")
        st.success(translated.text)
        
        # Copy feature
        st.code(translated.text)
        
    else:
        st.warning("Please enter some text!")
