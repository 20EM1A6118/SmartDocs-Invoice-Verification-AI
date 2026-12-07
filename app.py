
import streamlit as st

from invoice_extractor import extract_invoice_text
from invoice_parser import extract_invoice_details
from invoice_validator import validate_invoice

from database import (
    initialize_database,
    is_duplicate_invoice,
    save_invoice
)

st.set_page_config(
    page_title="SmartDocs Invoice Verification",
    page_icon="📄",
    layout="wide"
)

initialize_database()

st.title("📄 SmartDocs Invoice Verification")
st.write("Upload an invoice to extract and verify its information.")

st.divider()

uploaded_file = st.file_uploader(
    "Upload Invoice",
    type=["pdf", "png", "jpg", "jpeg"]
)

# Analyze uploaded invoice
if uploaded_file is not None:

    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("Analyze Invoice", type="primary"):

        try:
            with st.spinner("Analyzing invoice..."):

                extracted_text = extract_invoice_text(uploaded_file)

                details = extract_invoice_details(extracted_text)

                st.session_state["details"] = details
                st.session_state["extracted_text"] = extracted_text
                st.session_state["file_name"] = uploaded_file.name
                st.session_state["analyzed"] = True

        except Exception as error:
            st.error(f"Analysis failed: {error}")


# Display editable invoice details
if st.session_state.get("analyzed", False):

    details = st.session_state["details"]

    st.divider()
    st.subheader("Extracted Invoice Details")

    st.info(
        "Review the extracted information. "
        "You can correct any mistakes before verification."
    )

    col1, col2 = st.columns(2)

    with col1:

        vendor = st.text_input(
            "Vendor",
            value=details["vendor"],
            key="edit_vendor"
        )

        invoice_number = st.text_input(
            "Invoice Number",
            value=details["invoice_number"],
            key="edit_invoice_number"
        )

        invoice_date = st.text_input(
            "Invoice Date",
            value=details["invoice_date"],
            key="edit_invoice_date"
        )

    with col2:

        due_date = st.text_input(
            "Due Date",
            value=details["due_date"],
            key="edit_due_date"
        )

        subtotal = st.number_input(
            "Subtotal",
            min_value=0.0,
            value=float(details["subtotal"]),
            key="edit_subtotal"
        )

        tax = st.number_input(
            "Tax",
            min_value=0.0,
            value=float(details["tax"]),
            key="edit_tax"
        )

    grand_total = st.number_input(
        "Grand Total",
        min_value=0.0,
        value=float(details["grand_total"]),
        key="edit_grand_total"
    )

    # Re-verify corrected invoice
    if st.button("Re-Verify Invoice", type="primary"):

        corrected_details = {
            "vendor": vendor,
            "invoice_number": invoice_number,
            "invoice_date": invoice_date,
            "due_date": due_date,
            "subtotal": subtotal,
            "tax": tax,
            "grand_total": grand_total,
            "line_items": details["line_items"]
        }

        validation = validate_invoice(corrected_details)

        duplicate = is_duplicate_invoice(
            vendor,
            invoice_number
        )

        st.session_state["corrected_details"] = corrected_details
        st.session_state["validation"] = validation
        st.session_state["duplicate"] = duplicate
        st.session_state["verified"] = True

    # Show verification result
    if st.session_state.get("verified", False):

        corrected_details = st.session_state["corrected_details"]
        validation = st.session_state["validation"]
        duplicate = st.session_state["duplicate"]

        st.divider()
        st.subheader("Invoice Verification Result")

        if duplicate:

            st.error(
                "Duplicate Invoice Detected! "
                "This vendor and invoice number already exist."
            )

            st.warning("Needs Human Review")

        elif validation["status"] == "Checks Passed - Human Approval Required":

            st.success(validation["status"])

            if st.button("Save Checked Invoice"):

                saved = save_invoice(
                    corrected_details["vendor"],
                    corrected_details["invoice_number"],
                    st.session_state["file_name"],
                    corrected_details["grand_total"]
                )

                if saved:
                    st.success(
                        "Invoice recorded successfully in the database!"
                    )
                else:
                    st.error(
                        "Invoice could not be saved. "
                        "It may already exist."
                    )

        else:

            st.warning("Needs Human Review")

        for error in validation["errors"]:
            st.error(error)

        for warning in validation["warnings"]:
            st.warning(warning)

    # Display line items
    st.divider()
    st.subheader("Invoice Line Items")

    if details["line_items"]:
        st.table(details["line_items"])
    else:
        st.warning("No line items could be extracted.")

    # Original text
    with st.expander("View Original Extracted Text"):
        st.text(st.session_state["extracted_text"])


st.divider()

st.caption(
    "SmartDocs Invoice Verification | "
    "Human approval is always required."
)
