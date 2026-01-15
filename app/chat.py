"""Chat logic for PDF Q&A."""

from core.openai_client import ChatClient
from core.prompt_builder import build_system_prompt


def chat_with_pdf(user_question: str, pdf_text: str, chat_client: ChatClient) -> str:
    """
    Answer a user question about a PDF document.

    Args:
        user_question: Question from the user
        pdf_text: Extracted text from PDF
        chat_client: OpenAI chat client

    Returns:
        Assistant's response
    """
    system_prompt = build_system_prompt(pdf_text)

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_question},
    ]

    return chat_client.chat(messages)
