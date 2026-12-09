
def validate_invoice(details):
    """
    Validate extracted invoice information.
    Automated checks never authorize payment.
    """

    errors = []
    warnings = []

    # Safely read invoice information
    vendor = str(details.get("vendor") or "").strip()
    invoice_number = str(
        details.get("invoice_number") or ""
    ).strip()
    invoice_date = str(
        details.get("invoice_date") or ""
    ).strip()

    def get_amount(field):
        try:
            value = float(details.get(field) or 0)
            return value
        except (ValueError, TypeError):
            warnings.append(
                f"{field.replace('_', ' ').title()} "
                "is not a valid number."
            )
            return 0.0

    subtotal = get_amount("subtotal")
    tax = get_amount("tax")
    grand_total = get_amount("grand_total")

    # Check required fields
    if not vendor:
        warnings.append("Vendor name is missing.")

    if not invoice_number:
        warnings.append("Invoice number is missing.")

    if not invoice_date:
        warnings.append("Invoice date is missing.")

    if grand_total <= 0:
        warnings.append(
            "Grand total is missing or invalid."
        )

    # Check negative amounts
    if subtotal < 0 or tax < 0:
        errors.append(
            "Subtotal and tax cannot be negative."
        )

    # Check subtotal and tax calculation
    calculated_total = subtotal + tax

    if abs(calculated_total - grand_total) > 0.01:
        errors.append(
            f"Total mismatch: Expected "
            f"{calculated_total:.2f}, "
            f"but invoice shows {grand_total:.2f}."
        )

    # Check line-item amounts
    line_items = details.get("line_items") or []

    if line_items:

        calculated_subtotal = 0.0

        for item in line_items:

            try:
                quantity = float(item["quantity"])
                price = float(item["price"])

                if quantity <= 0 or price < 0:
                    errors.append(
                        "Invalid quantity or price "
                        "found in line items."
                    )
                    continue

                calculated_subtotal += quantity * price

            except (KeyError, TypeError, ValueError):
                warnings.append(
                    "A line item contains invalid data."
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

    # Final status
    if errors or warnings:
        status = "Needs Human Review"
    else:
        status = "Checks Passed - Human Approval Required"

    return {
        "status": status,
        "errors": errors,
        "warnings": warnings
    }
