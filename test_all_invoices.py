
from pathlib import Path
from invoice_parser import extract_invoice_details
from invoice_validator import validate_invoice

files = [
    "test_invoice.txt",
    "test_invoice_2.txt",
    "test_invoice_3.txt",
    "test_invoice_4.txt",
    "test_invoice_5.txt"
]

for filename in files:
    print("\n" + "=" * 50)
    print("Testing:", filename)
    print("=" * 50)

    path = Path(filename)

    if not path.exists():
        print("File not found - skipped")
        continue

    try:
        text = path.read_text(encoding="utf-8")
        details = extract_invoice_details(text)
        result = validate_invoice(details)

        print("Extraction method:", details.get("extraction_method"))
        print("Vendor:", details.get("vendor"))
        print("Invoice number:", details.get("invoice_number"))
        print("Subtotal:", details.get("subtotal"))
        print("Tax:", details.get("tax"))
        print("Grand total:", details.get("grand_total"))
        print("Validation status:", result["status"])
        print("Errors:", result["errors"])
        print("Warnings:", result["warnings"])

    except Exception as error:
        print("Test failed:", error)
