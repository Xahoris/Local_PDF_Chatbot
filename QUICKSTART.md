# Quick Start Guide

## Running the Application

1. **Ensure dependencies are installed**:
```bash
uv sync
```

2. **Verify environment setup**:
```bash
python -c "from config.settings import get_settings; print('✅ Configuration OK')"
```

3. **Launch the application**:
```bash
uv run python main.py
```

Or simply:
```bash
python main.py
```

4. **Access the interface**:
- Open your browser
- Navigate to the URL shown in the terminal (typically http://127.0.0.1:7860)

## Using the Application

1. **Upload a PDF**:
   - Click "Upload PDF" button
   - Select a short PDF file (recommended under 50KB)
   - Wait for "✅ PDF loaded successfully" message

2. **Ask Questions**:
   - Type your question in the text box
   - Press Enter or click "Send"
   - View the AI response in the chat window

3. **Example Questions**:
   - "What is the main topic of this document?"
   - "Summarize the key points"
   - "What does the author say about [specific topic]?"

## Troubleshooting

### API Key Error
If you get an OpenAI API error, check that your `.env` file contains:
```
OPENAI_API_KEY=your-actual-api-key
```

### PDF Too Large
If you get "PDF exceeds maximum character limit":
- Try a shorter document
- Current limit: 50,000 characters
- Tip: A typical page is ~2,000 characters

### No Text Extracted
If you get "PDF contains no extractable text":
- The PDF might be image-based (scanned)
- Try a PDF with selectable text

## Development Commands

Format code:
```bash
uv run ruff format .
```

Check linting:
```bash
uv run ruff check .
```

Fix linting issues:
```bash
uv run ruff check . --fix
```
