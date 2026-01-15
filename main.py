"""PDF Chatbot main application."""

from app.ui import create_ui


def main():
    """Launch the PDF Chatbot application."""
    demo = create_ui()
    demo.launch()


if __name__ == "__main__":
    main()
