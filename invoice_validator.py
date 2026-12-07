
def validate_invoice(details):

    errors = []
    warnings = []

    subtotal = details["subtotal"]
    tax = details["tax"]
    grand_total = details["grand_total"]

    # Check required fields
    if not details["vendor"]:
        warnings.append("Vendor name is missing.")

    if not details["invoice_number"]:
        warnings.append("Invoice number is missing.")

    if not details["invoice_date"]:
        warnings.append("Invoice date is missing.")

    if grand_total <= 0:
        warnings.append("Grand total is missing or invalid.")

    # Check subtotal and tax
    calculated_total = subtotal + tax

    if abs(calculated_total - grand_total) > 0.01:
        errors.append(
            f"Total mismatch: Expected {calculated_total:.2f}, "
            f"but invoice shows {grand_total:.2f}."
        )

    # Check line-item amounts
    line_items = details.get("line_items", [])

    if line_items:

        calculated_subtotal = sum(
            item["quantity"] * item["price"]
            for item in line_items
        )

        if abs(calculated_subtotal - subtotal) > 0.01:
            errors.append(
                f"Line-item mismatch: Expected subtotal "
                f"{calculated_subtotal:.2f}, "
                f"but invoice shows {subtotal:.2f}."
            )

    else:
        warnings.append(
            "Line items could not be extracted. "
            "Please verify them manually."
        )

    # Final verification status
    if errors or warnings:
        status = "Needs Human Review"
    else:
        status = "Checks Passed - Human Approval Required"

    return {
        "status": status,
        "errors": errors,
        "warnings": warnings
    }
