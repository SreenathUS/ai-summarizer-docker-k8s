from fastapi import FastAPI, Body
from transformers import pipeline

app = FastAPI(title="AI Summarizer API")

# Load summarization pipeline
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

@app.post("/summarize")
def summarize_text(text: str = Body(..., embed=True)):
    summary = summarizer(text, max_length=100, min_length=30, do_sample=False)
    return {"summary": summary[0]['summary_text']}
