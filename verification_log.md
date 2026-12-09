# SmartDocs Invoice Verification – Test Log

## Testing Environment
- Application: SmartDocs Invoice Verification
- Language: Python
- Interface: Streamlit
- AI extraction: Google Gemini
- OCR: Tesseract
- Database: SQLite

## Test Results

| Test | Input | Expected Result | Actual Result |
|---|---|---|---|
| 1 | test_invoice.txt | Extract invoice and validate amounts | Passed |
| 2 | test_invoice_2.txt | Extract invoice and validate amounts | Passed |
| 3 | test_invoice_3.txt | Extract invoice and validate amounts | Passed |
| 4 | test_invoice_4.txt | Detect incorrect grand total | Correctly flagged total mismatch |
| 5 | test_scanned_invoice.png | OCR, extract and validate scanned invoice | Passed |

## Detailed Verification

### Test 1–3: Valid invoices
- Gemini AI extracted invoice information.
- Subtotal: 94,000
- Tax: 16,920
- Grand Total: 110,920
- Validation: Checks Passed - Human Approval Required.

### Test 4: Incorrect total
- Invoice: INV-2026-004
- Expected total: 110,920
- Extracted total: 120,000
- Validation correctly reported a total mismatch.
- Status: Needs Human Review.

### Test 5: Scanned invoice
- File: test_scanned_invoice.png
- Vendor: ABC Technologies
- Invoice Number: OCR-1001
- OCR extracted three line items.
- Subtotal: 94,000
- GST: 16,920
- Grand Total: 110,920
- Extraction: Gemini AI
- Validation: Checks Passed - Human Approval Required.

## Additional Test: Empty Input
- File: test_invoice_5.txt
- File size: 0 bytes
- Application returned missing-field warnings.
- Status: Needs Human Review.

## Database Test
- Database creation test completed successfully.
- Duplicate invoice detection test completed successfully.

## Human Approval
The system does not automatically approve or pay invoices. Human review and approval are required before an invoice is treated as ready for processing.
