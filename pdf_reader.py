# tools/pdf_reader.py
import PyPDF2

def read_pdf(file_path: str, max_pages: int = 5):
    text = ""
    with open(file_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for i, page in enumerate(reader.pages):
            if i >= max_pages:
                break
            text += page.extract_text() + "\n"
    return text