# SmartDocs Invoice Verification – Test Log

## Test 1 – Duplicate Invoice
- File: test_invoice.pdf
- Expected: Detect duplicate invoice.
- Result: Duplicate invoice detected.
- Status: PASS

## Test 2 – Valid Invoice
- File: test_invoice_2.pdf
- Expected: All checks should pass.
- Result: Checks passed; invoice recorded in database.
- Status: PASS

## Test 3 – Valid Invoice
- File: test_invoice_3.pdf
- Expected: All checks should pass.
- Result: Checks passed.
- Status: PASS

## Test 4 – Incorrect Grand Total
- File: test_invoice_4.pdf
- Expected: Detect total mismatch.
- Result: Mismatch detected. After manual correction, checks passed.
- Status: PASS

## Test 5 – Missing Information
- File: test_invoice_5.pdf
- Expected: Detect missing vendor and invoice number.
- Result: Both missing fields were identified. Line items were extracted.
- Status: PASS

## Important Note
The application assists with invoice verification.
Human approval is always required before payment.