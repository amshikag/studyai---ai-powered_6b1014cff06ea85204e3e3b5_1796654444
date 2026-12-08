from pathlib import Path
from PyPDF2 import PdfReader
from docx import Document

def extract_text_from_file(file_path, extension):

    extension = extension.lower()

    # Extract text from PDF
    if extension == "pdf":

        reader = PdfReader(file_path)

        pages = []

        for page in reader.pages:
            text = page.extract_text() or ""
            pages.append(text)

        return "\n".join(pages).strip()

    # Extract text from DOCX
    elif extension == "docx":

        document = Document(file_path)

        paragraphs = [
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        ]

        return "\n".join(paragraphs).strip()

    # Extract text from TXT
    elif extension == "txt":

        return Path(file_path).read_text(
            encoding="utf-8-sig"
        ).strip()

    else:
        raise ValueError("Unsupported file format")