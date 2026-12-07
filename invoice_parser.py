
import re


def extract_invoice_details(text):

    details = {
        "vendor": "",
        "invoice_number": "",
        "invoice_date": "",
        "due_date": "",
        "subtotal": 0.0,
        "tax": 0.0,
        "grand_total": 0.0,
        "line_items": []
    }

    # Extract invoice number
    match = re.search(
        r"Invoice\s*(?:Number|No\.?)\s*[:#]?\s*([A-Z0-9-]+)",
        text,
        re.IGNORECASE
    )

    if match:
        details["invoice_number"] = match.group(1)

    # Extract invoice date
    match = re.search(
        r"Invoice\s*Date\s*:\s*(.+)",
        text,
        re.IGNORECASE
    )

    if match:
        details["invoice_date"] = match.group(1).strip()

    # Extract due date
    match = re.search(
        r"Due\s*Date\s*:\s*(.+)",
        text,
        re.IGNORECASE
    )

    if match:
        details["due_date"] = match.group(1).strip()

    # Extract vendor
    match = re.search(
        r"Vendor\s*:\s*(.+)",
        text,
        re.IGNORECASE
    )

    if match:
        details["vendor"] = match.group(1).strip()

    # Extract subtotal
    match = re.search(
        r"(?im)^\s*Subtotal\s*:\s*₹?\s*([\d,]+\.?\d*)",
        text
    )

    if match:
        details["subtotal"] = float(
            match.group(1).replace(",", "")
        )

    # Extract GST or tax
    match = re.search(
        r"(?im)^\s*(?:GST|Tax)\s*:\s*₹?\s*([\d,]+\.?\d*)",
        text
    )

    if match:
        details["tax"] = float(
            match.group(1).replace(",", "")
        )

    # Extract grand total
    match = re.search(
        r"(?im)^\s*Grand\s*Total\s*:\s*₹?\s*([\d,]+\.?\d*)",
        text
    )

    if match:
        details["grand_total"] = float(
            match.group(1).replace(",", "")
        )

    # Extract line items
    lines = text.splitlines()

    for line in lines:

        match = re.match(
            r"^\s*(.+?)\s+(\d+)\s+([\d,]+\.?\d*)\s*$",
            line
        )

        if match:

            item_name = match.group(1).strip()

            # Ignore table headings
            if item_name.lower() not in ["item", "quantity", "price"]:

                details["line_items"].append({
                    "item": item_name,
                    "quantity": int(match.group(2)),
                    "price": float(
                        match.group(3).replace(",", "")
                    )
                })

    return details
