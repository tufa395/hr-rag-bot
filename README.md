# HR Policy Assistant

A small RAG chatbot: it finds the relevant paragraphs of a policy document
(keyword retrieval) and asks Gemini to answer from those paragraphs only.

## Run
    pip install -r requirements.txt
    export GEMINI_API_KEY="your-key"     # Windows PowerShell: $env:GEMINI_API_KEY="your-key"
    streamlit run app.py

Get a key from Google AI Studio. The sample policy is made up.

## Limits and next steps
- Keyword search only, English only. Next: embeddings and a vector database.
- Text files only. Next: PDF support.
