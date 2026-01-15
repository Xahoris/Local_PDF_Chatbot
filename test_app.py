"""Test script for PDF Chatbot functionality."""

from config.settings import get_settings
from core.openai_client import ChatClient
from core.pdf_loader import extract_text_from_pdf
from app.chat import chat_with_pdf


def test_pdf_extraction():
    """Test PDF text extraction."""
    print("=" * 50)
    print("TEST 1: PDF Extraction")
    print("=" * 50)
    
    settings = get_settings()
    pdf_path = "data\\raw\\file-sample_150kB.pdf"
    
    try:
        text = extract_text_from_pdf(pdf_path, settings.max_pdf_chars)
        print(f"✅ PDF extracted successfully")
        print(f"   Characters: {len(text)}")
        print(f"   Preview: {text[:100]}...")
        return text
    except Exception as e:
        print(f"❌ Failed: {e}")
        return None


def test_chat(pdf_text):
    """Test chat functionality."""
    print("\n" + "=" * 50)
    print("TEST 2: Chat with PDF")
    print("=" * 50)
    
    if not pdf_text:
        print("⏭️  Skipping (no PDF text)")
        return
    
    settings = get_settings()
    chat_client = ChatClient(
        api_key=settings.openai_api_key,
        model=settings.model_name
    )
    
    question = "What is the first word in this document?"
    print(f"Question: {question}")
    
    try:
        response = chat_with_pdf(question, pdf_text, chat_client)
        print(f"✅ Got response:")
        print(f"   {response[:200]}...")
    except Exception as e:
        print(f"❌ Failed: {e}")


def main():
    """Run all tests."""
    print("\n🧪 PDF Chatbot Testing\n")
    
    # Test 1: PDF extraction
    pdf_text = test_pdf_extraction()
    
    # Test 2: Chat (requires API call)
    test_choice = input("\n⚠️  Test chat? This will use OpenAI API credits (y/n): ")
    if test_choice.lower() == 'y':
        test_chat(pdf_text)
    else:
        print("⏭️  Skipping chat test")
    
    print("\n" + "=" * 50)
    print("✅ Testing complete!")
    print("=" * 50)


if __name__ == "__main__":
    main()
