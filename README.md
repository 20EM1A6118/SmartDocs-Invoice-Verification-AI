# SmartDocs Invoice Verification

An AI-powered invoice extraction and verification application built using Python, Streamlit, Google Gemini, Tesseract OCR, and SQLite.

## Project Overview

SmartDocs helps extract important information from invoices and identify possible errors before payment processing.

Users can upload PDF or image invoices. The application extracts invoice information, validates financial calculations, checks for duplicate invoices, and requires human review before saving a verified invoice.

## Features

- Upload PDF and image invoices.
- Extract text from digital PDFs and scanned invoices.
- Use Tesseract OCR for scanned documents.
- Use Google Gemini AI to extract structured invoice information.
- Use regex as a fallback extraction method.
- Extract vendor name, invoice number, invoice date, due date, subtotal, tax, grand total, and line items.
- Validate subtotal, tax, grand total, and line-item calculations.
- Detect duplicate invoices using SQLite.
- Allow users to review and correct extracted information.
- Require human approval before saving an invoice.

## Technology Stack

- Python
- Streamlit
- Google Gemini API
- Tesseract OCR
- PyMuPDF
- Pillow
- Pytesseract
- SQLite
- Pandas

## Project Structure

```text
SmartDocs_Invoice_AI/
│
├── app.py
├── invoice_extractor.py
├── invoice_parser.py
├── invoice_validator.py
├── database.py
├── test_database.py
├── test_validator.py
├── test_all_invoices.py
├── verification_log.md
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── test_invoice.txt
├── test_invoice_2.txt
├── test_invoice_3.txt
├── test_invoice_4.txt
└── test_scanned_invoice.png
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SmartDocs_Invoice_AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure Gemini API

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never upload your API key to GitHub.

### 6. Install Tesseract OCR

Install Tesseract OCR and configure its executable path in `invoice_extractor.py`.

### 7. Run the application

```bash
streamlit run app.py
```

## Invoice Verification Workflow

1. Upload an invoice.
2. Extract text using PDF extraction or OCR.
3. Extract structured invoice information using Gemini AI.
4. Use regex fallback if AI extraction fails.
5. Validate invoice fields and financial calculations.
6. Check for duplicate invoices.
7. Allow the user to review and correct extracted details.
8. Require human approval before saving.

## Validation Checks

- Required invoice information.
- Positive grand total.
- Subtotal plus tax equals grand total.
- Line-item quantity multiplied by price matches subtotal.
- Missing or invalid information is flagged for human review.

## Testing

The project was tested with:
- Three valid text invoices.
- One invoice with an incorrect grand total.
- One scanned invoice image.
- One additional empty-input test.
- Database creation and duplicate-detection tests.

See `verification_log.md` for the test results.

## Important Note

This application assists with invoice extraction and verification. It does not automatically authorize payments. Human review and approval remain necessary.

## Future Improvements

- Support more invoice layouts and languages.
- Improve OCR accuracy for low-quality scans.
- Add stronger validation rules.
- Improve audit logs and reporting.
- Deploy the application for online access.
