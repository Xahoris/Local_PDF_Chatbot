"""Gradio UI for PDF Chatbot."""

import gradio as gr

from app.chat import chat_with_pdf
from config.settings import get_settings
from core.openai_client import ChatClient
from core.pdf_loader import extract_text_from_pdf


def create_ui() -> gr.Blocks:
    """Create and return Gradio interface."""
    settings = get_settings()
    chat_client = ChatClient(api_key=settings.openai_api_key, model=settings.model_name)

    with gr.Blocks(title="PDF Chatbot") as demo:
        pdf_text_state = gr.State("")
        
        gr.Markdown("# 📄 PDF Chatbot")
        gr.Markdown("Upload a PDF and ask questions about its content.")

        with gr.Row():
            with gr.Column(scale=1):
                pdf_upload = gr.File(
                    label="Upload PDF", file_types=[".pdf"], type="filepath"
                )
                upload_status = gr.Textbox(
                    label="Status",
                    interactive=False,
                    placeholder="Upload a PDF to start",
                )

            with gr.Column(scale=2):
                chatbot = gr.Chatbot(label="Chat", height=400)
                user_input = gr.Textbox(
                    label="Ask a question",
                    placeholder="Type your question here...",
                    interactive=False,
                )
                submit_btn = gr.Button("Send", interactive=False)

        def handle_pdf_upload(pdf_file):
            """Handle PDF file upload and extraction."""
            print(f"[DEBUG] handle_pdf_upload called with: {pdf_file}")
            print(f"[DEBUG] Type: {type(pdf_file)}")
            
            if pdf_file is None:
                print("[DEBUG] No file uploaded")
                return (
                    "",
                    "No file uploaded",
                    gr.update(interactive=False),
                    None,
                    gr.update(interactive=False),
                )

            try:
                # Convert to string if it's a NamedString or other type
                pdf_path = str(pdf_file)
                print(f"[DEBUG] File path: {pdf_path}")
                
                # Check if file exists
                import os
                if not os.path.exists(pdf_path):
                    raise FileNotFoundError(f"File not found: {pdf_path}")
                print(f"[DEBUG] File exists: {os.path.exists(pdf_path)}")
                
                print(f"[DEBUG] Attempting to extract text from: {pdf_path}")
                text = extract_text_from_pdf(pdf_path, settings.max_pdf_chars)
                char_count = len(text)
                print(f"[DEBUG] Successfully extracted {char_count} characters")
                print(f"[DEBUG] About to return success tuple")
                
                result = (
                    text,
                    f"✅ PDF loaded successfully ({char_count} characters)",
                    gr.update(interactive=True),
                    None,
                    gr.update(interactive=True),
                )
                print(f"[DEBUG] Return tuple created, length: {len(result)}")
                return result
            except Exception as e:
                error_msg = f"{type(e).__name__}: {str(e)}" if str(e) else type(e).__name__
                print(f"[ERROR] Exception occurred: {error_msg}")
                import traceback
                traceback.print_exc()
                return (
                    "",
                    f"❌ Error: {error_msg}",
                    gr.update(interactive=False),
                    None,
                    gr.update(interactive=False),
                )

        def handle_chat(user_question, chat_history, pdf_text):
            """Handle user question and get response."""
            if not pdf_text:
                return chat_history, ""

            if not user_question.strip():
                return chat_history, ""

            try:
                response = chat_with_pdf(user_question, pdf_text, chat_client)
                # Gradio 6.3 Chatbot format: list of dicts with 'role' and 'content'
                if chat_history is None:
                    chat_history = []
                chat_history.append({"role": "user", "content": user_question})
                chat_history.append({"role": "assistant", "content": response})
                return chat_history, ""
            except Exception as e:
                if chat_history is None:
                    chat_history = []
                chat_history.append({"role": "user", "content": user_question})
                chat_history.append({"role": "assistant", "content": f"Error: {str(e)}"})
                return chat_history, ""

        pdf_upload.change(
            fn=handle_pdf_upload,
            inputs=[pdf_upload],
            outputs=[pdf_text_state, upload_status, user_input, chatbot, submit_btn],
        )

        submit_btn.click(
            fn=handle_chat,
            inputs=[user_input, chatbot, pdf_text_state],
            outputs=[chatbot, user_input],
        )

        user_input.submit(
            fn=handle_chat,
            inputs=[user_input, chatbot, pdf_text_state],
            outputs=[chatbot, user_input],
        )

    return demo
