
import os
import fitz
from PIL import Image
import pytesseract
import io

# Connect Python to the Tesseract OCR application
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR"

pytesseract.pytesseract.tesseract_cmd = os.path.join(
    TESSERACT_PATH,
    "tesseract.exe"
)

# Add Tesseract folder to Windows PATH
os.environ["PATH"] += os.pathsep + TESSERACT_PATH


def extract_text_from_pdf(uploaded_file):
    """Extract text from a PDF invoice."""

    pdf_bytes = uploaded_file.read()

    document = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    extracted_text = ""

    try:
        for page in document:
            page_text = page.get_text()

            # If the PDF has no selectable text, use OCR
            if not page_text.strip():
                pix = page.get_pixmap(
                    matrix=fitz.Matrix(2, 2)
                )

                image = Image.open(
                    io.BytesIO(pix.tobytes("png"))
                )

                page_text = pytesseract.image_to_string(image)

            extracted_text += page_text + "\n"

    finally:
        document.close()

    if not extracted_text.strip():
        raise ValueError("No text could be extracted from the PDF.")

    return extracted_text


def extract_text_from_image(uploaded_file):
    """Extract text from an invoice image."""

    image_bytes = uploaded_file.read()

    image = Image.open(
        io.BytesIO(image_bytes)
    )

    extracted_text = pytesseract.image_to_string(image)

    if not extracted_text.strip():
        raise ValueError("No text could be extracted from the image.")

    return extracted_text


def extract_invoice_text(uploaded_file):
    """Identify file type and extract invoice text."""

    uploaded_file.seek(0)

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".pdf"):
        return extract_text_from_pdf(uploaded_file)

    elif file_name.endswith((".png", ".jpg", ".jpeg")):
        return extract_text_from_image(uploaded_file)

    else:
        raise ValueError("Unsupported invoice format")
