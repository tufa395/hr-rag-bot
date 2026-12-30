import os
import re

import streamlit as st
from google import genai

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
STOPWORDS = {"a", "an", "the", "is", "are", "of", "to", "in", "for", "how", "many",
             "what", "when", "do", "does", "i", "can", "per", "and", "my"}


def words(text):
    """Return the important words of a text."""
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOPWORDS


def split_into_chunks(text):
    """Each paragraph becomes one chunk."""
    return [p.strip() for p in text.split("\n\n") if p.strip()]


def retrieve(question, chunks, top_k=3):
    """Pick the chunks that share the most words with the question."""
    q = words(question)
    scored = sorted(chunks, key=lambda c: len(q & words(c)), reverse=True)
    return [c for c in scored[:top_k] if q & words(c)]


def ask_gemini(question, context):
    client = genai.Client()  # reads GEMINI_API_KEY
    prompt = (
        "Answer using only the context below. "
        "If the answer is not there, say you don't know.\n\n"
        f"Context:\n{context}\n\nQuestion: {question}"
    )
    return client.models.generate_content(model=MODEL, contents=prompt).text


def main():
    st.title("HR Policy Assistant")
    uploaded = st.file_uploader("Upload a policy (.txt)", type="txt")
    if uploaded:
        text = uploaded.read().decode("utf-8")
    else:
        with open("policy.txt", encoding="utf-8") as f:
            text = f.read()

    question = st.text_input("Ask a question in English")
    if not question:
        return

    found = retrieve(question, split_into_chunks(text))
    if not found:
        st.warning("Nothing about this was found in the document.")
        return

    try:
        st.write(ask_gemini(question, "\n\n".join(found)))
    except Exception as error:
        st.error(f"Gemini API error: {error}")

    with st.expander("Sources"):
        for chunk in found:
            st.write(chunk)


if __name__ == "__main__":
    main()
