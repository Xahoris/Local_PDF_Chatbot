# PDF Chatbot (OpenAI API)

A simple PDF chatbot that allows you to ask questions about PDF documents using OpenAI's GPT-4o-mini model.

## Features

- 📄 Upload PDF files through a simple web interface
- 💬 Ask questions about the PDF content
- 🤖 Powered by OpenAI's `gpt-4o-mini` model
- 🎨 Clean Gradio interface with chat history

## Requirements

- Python 3.10+
- OpenAI API key

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd local-pdf-chatbot
```

2. Set up your OpenAI API key in `.env` file:
```
OPENAI_API_KEY=your-api-key-here
```

3. Install dependencies using uv:
```bash
uv sync
```

## Usage

Run the application:
```bash
uv run python main.py
```

This will launch a Gradio web interface. Then:
1. Upload a PDF file (recommended: short PDFs under 50,000 characters)
2. Wait for the success message
3. Ask questions about the PDF content
4. Get AI-powered answers based on the document

## Project Structure

```
local-pdf-chatbot/
├── app/
│   ├── __init__.py
│   ├── chat.py         # Chat logic
│   └── ui.py           # Gradio interface
├── core/
│   ├── __init__.py
│   ├── pdf_loader.py   # PDF text extraction
│   ├── openai_client.py # OpenAI API wrapper
│   └── prompt_builder.py # System prompt construction
├── config/
│   ├── __init__.py
│   └── settings.py     # Application settings
├── prompts/
│   └── system_prompt.txt # System prompt template
├── data/
│   └── raw/           # Place sample PDFs here
├── main.py            # Application entry point
├── .env               # Environment variables (not in git)
└── pyproject.toml     # Project dependencies
```

## Limitations

- Designed for **short PDFs** (under 50,000 characters)
- No RAG or vector database implementation
- Single PDF at a time
- No streaming responses
- Basic error handling

## Future Enhancements

- Token-aware text truncation
- RAG support for large documents
- Multi-PDF support
- Model selection in UI
- Streaming responses
- Enhanced error handling

## License

MIT
