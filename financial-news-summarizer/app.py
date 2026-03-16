import sys
sys.path.insert(0, '.')
import streamlit as st
from src.summarizer import summarize_text

st.set_page_config(page_title="Financial News Summarizer")

st.title("📊 Financial News Summarizer")

st.write("Paste a financial news article and generate a quick summary.")

news = st.text_area("Enter News Article")

if st.button("Generate Summary"):
    if news.strip() != "":
        summary = summarize_text(news)
        st.subheader("Generated Summary")
        st.success(summary)
    else:
        st.warning("Please enter some text.")