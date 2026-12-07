
# SmartDocs Invoice Verification AI

## Project Overview
SmartDocs is a Python-based invoice verification application that extracts invoice information from PDF and image files and checks for common errors.

## Features
- Upload PDF and image invoices.
- Extract text using PyMuPDF and Tesseract OCR.
- Extract vendor details, invoice numbers, dates, totals, and line items.
- Edit extracted information before verification.
- Validate subtotal, tax, and grand total.
- Detect duplicate invoices using SQLite.
- Identify missing information and calculation errors.
- Display verification results for human review.

## Technologies Used
- Python
- Streamlit
- PyMuPDF
- Tesseract OCR
- Pillow
- SQLite
- Regular Expressions

## How to Run

1. Clone or download this repository.
2. Create and activate a virtual environment.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Install Tesseract OCR separately and configure its path in `invoice_extractor.py`.

5. Run the application:

   `python -m streamlit run app.py`

## Testing
Tested with five sample invoices, including:
- Valid invoices
- Duplicate invoice
- Incorrect grand total
- Missing vendor and invoice number

See `verification_log.md` for test results.

## Limitations
- OCR and text extraction may not be accurate for every invoice layout.
- Complex invoice formats may require manual corrections.
- Duplicate detection depends on vendor name and invoice number.
- Human approval is always required before payment.

## Important
This application assists with invoice verification. It does not authorize or automatically process payments.
