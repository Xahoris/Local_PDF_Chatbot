"""PDF text extraction utilities."""

import fitz


def extract_text_from_pdf(pdf_path: str, max_chars: int = 100000) -> str:
    """
    Extract text from a PDF file.

    Args:
        pdf_path: Path to the PDF file
        max_chars: Maximum number of characters to extract

    Returns:
        Extracted text from the PDF

    Raises:
        ValueError: If PDF is empty or exceeds character limit
    """
    doc = fitz.open(pdf_path)
    text = ""

    for page in doc:
        text += page.get_text()
        if len(text) > max_chars:
            doc.close()
            raise ValueError(
                f"PDF exceeds maximum character limit of {max_chars} characters"
            )

    doc.close()

    if not text.strip():
        raise ValueError("PDF contains no extractable text")

    return text.strip()

# if __name__ == "__main__":
#     # Example usage

#     pdf_file_path = "core/file-sample_150kB.pdf"
#     ""
#     try:
#         extracted_text = extract_text_from_pdf(pdf_file_path)
#         print("Extracted Text:")
#         print(extracted_text)
#     except ValueError as e:
#         print(f"Error: {e}")