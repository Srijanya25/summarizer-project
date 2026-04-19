import streamlit as st
from summarizer import summarize_text

st.title("📄 Lecture Notes Summarizer")

text = st.text_area("Paste your lecture text here:", height=300)

if st.button("Summarize"):
    if text.strip():
        with st.spinner("Summarizing... 📝"):
            result = summarize_text(text)
        st.subheader("Summary")
        st.text(result)
    else:
        st.warning("Please enter some text to summarize!")