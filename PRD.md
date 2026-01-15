# Product Requirement Document (PRD) – PDF Chatbot (OpenAI API)

## 1. Context and Objective
The **PDF Chatbot** project aims to create a **functional prototype (MVP)** allowing a user to ask questions about a PDF file using the **OpenAI API (`gpt-4o-mini`)**.

The project focuses on **short PDFs**, without implementing RAG or embeddings, and is designed as an educational prototype to understand prompt-based document querying.

### Main objectives:
- Allow users to upload PDFs
- Extract text from the PDF and inject it into the LLM prompt
- Answer user questions using OpenAI’s `gpt-4o-mini`
- Provide a simple graphical interface (Gradio)

---

## 2. Scope

### Included:
- PDF file upload
- Text extraction via PyMuPDF
- Dynamic prompt construction with PDF content
- OpenAI Chat Completions API call
- Gradio UI for interactive chat with simple history

### Excluded (outside MVP):
- RAG or vector database
- Chunking or large PDF handling
- Multi-PDF simultaneous usage
- Automatic summarization
- LangChain or advanced orchestration frameworks
- Streaming responses or token usage optimization

---

## 3. Technical Stack

| Component | Technology | Justification |
|---------|-----------|---------------|
| LLM | OpenAI API (`gpt-4o-mini`) | Lightweight, fast, cost-efficient |
| PDF parsing | PyMuPDF (fitz) | Reliable and fast text extraction |
| UI | Gradio | Rapid prototyping |
| Prompt management | Native Python | Simple and flexible |
| Language | Python 3.10+ | Mature ecosystem |
| Secrets | Environment variables | Secure API key handling |

---

## 4. MVP Architecture

```
Gradio UI
   │
PDF Loader (PyMuPDF)
   │
Prompt Builder
   │
OpenAI API (gpt-4o-mini)
```

---

## 5. Project Structure

```
pdf-chatbot-openai/
├── app/
│   ├── main.py
│   ├── ui.py
│   └── chat.py
├── core/
│   ├── pdf_loader.py
│   ├── prompt_builder.py
│   └── openai_client.py
├── prompts/
│   └── system_prompt.txt
├── data/
│   └── raw/
├── config/
│   └── settings.py
├── requirements.txt
└── README.md
```

---

## 6. Context Management

- PDFs are assumed to be short
- Full text injected into system prompt
- Optional character limit for safety

### System Prompt Example
```
You are an assistant specialized in analyzing PDF documents.

Rules:
- Answer only using the document.
- If information is missing, say so.
- Do not invent information.

Document content:
{{PDF_CONTENT}}
```

---

## 7. MVP Functional Pipeline

1. Upload PDF
2. Extract text
3. Build prompt
4. Call OpenAI API
5. Display response

---

## 8. MVP Work Plan

| Day | Objective |
|----|----------|
| 1 | OpenAI API + PDF extraction |
| 2 | Prompt + API integration |
| 3 | Gradio UI |

---

## 9. Future Enhancements

- Token-aware truncation
- RAG for large PDFs
- Multi-PDF support
- Model selection
- Streaming responses

---

**Version**: 2.0  
**Date**: 2026-01-14  
**Author**: PDF Chatbot Team
