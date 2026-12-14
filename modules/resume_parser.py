
import pymupdf


def extract_resume_text(pdf_path):

    extracted_text = ""

    with pymupdf.open(pdf_path) as document:

        for page in document:
            extracted_text += page.get_text()

    if not extracted_text.strip():
        raise ValueError("No readable text found in the PDF.")

    return extracted_text
