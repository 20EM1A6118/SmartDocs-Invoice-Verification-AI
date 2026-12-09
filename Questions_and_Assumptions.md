# Questions and Assumptions

## Questions

1. Should the system support multiple invoice currencies and different tax formats?
2. Should duplicate detection consider only vendor name and invoice number, or also invoice date and total amount?
3. What should happen when OCR or AI extraction returns incomplete or uncertain information?
4. Are there specific invoice formats or languages that should receive priority?

## Assumptions

1. Invoices may be uploaded as PDF, PNG, JPG, or JPEG files.
2. Invoice information may appear in different layouts.
3. Extracted information should be reviewed before saving.
4. Missing or uncertain information should be flagged rather than guessed.
5. Financial calculations should be checked using validation rules.
6. Duplicate invoices should be identified using normalized vendor names and invoice numbers.
7. Gemini AI is used for structured extraction, with regex as a fallback.
8. Human approval is required before an invoice is treated as ready for payment processing.
9. The application is a verification assistant and does not initiate payments.

## Limitations

1. Extraction accuracy may vary depending on document quality and layout.
2. OCR can produce errors with blurred or low-resolution scans.
3. Complex invoice formats may require additional extraction rules.
4. The current duplicate check uses vendor name and invoice number.
5. Human review is necessary before final approval.
