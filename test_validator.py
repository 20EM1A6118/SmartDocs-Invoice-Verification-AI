
from invoice_validator import validate_invoice


invoice = {
    "vendor": "ABC Technologies",
    "invoice_number": "INV-001",
    "invoice_date": "01-12-2026",
    "due_date": "15-12-2026",
    "subtotal": 1000.00,
    "tax": 180.00,
    "grand_total": 1180.00,
    "line_items": [
        {
            "item": "Software Services",
            "quantity": 2,
            "price": 500.00
        }
    ]
}

result = validate_invoice(invoice)

print("VALIDATION RESULT")
print("-----------------")

print("Status:", result["status"])

print("Errors:")
for error in result["errors"]:
    print("-", error)

print("Warnings:")
for warning in result["warnings"]:
    print("-", warning)
