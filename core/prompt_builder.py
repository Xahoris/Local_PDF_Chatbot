"""Prompt building utilities."""

from pathlib import Path


def build_system_prompt(pdf_text: str) -> str:
    """
    Build system prompt with PDF content injected.

    Args:
        pdf_text: Extracted text from PDF

    Returns:
        Complete system prompt with PDF content
    """
    template_path = Path(__file__).parent.parent / "prompts" / "system_prompt.txt"
    template = template_path.read_text(encoding="utf-8")

    return template.replace("{{PDF_CONTENT}}", pdf_text)
