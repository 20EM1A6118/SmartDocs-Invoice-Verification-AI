
from database import (
    initialize_database,
    is_duplicate_invoice,
    save_invoice
)

initialize_database()

print("Database created successfully!")

save_invoice(
    "ABC Technologies",
    "INV-2026-001",
    "test_invoice.pdf",
    110920
)

if is_duplicate_invoice("ABC Technologies", "INV-2026-001"):
    print("Duplicate invoice detected!")
else:
    print("Invoice not found.")
