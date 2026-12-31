
from .models import Invoice
from .line_item_parser import extract_amount_summary, extract_line_items
def verify_invoice(details, extracted_text):

    issues = []

    # Check missing fields
    for field, value in details.items():
        if not value or value == "Not found":
            issues.append(f"Missing {field}")

    # Check total amount
    try:
        amount = float(details["total_amount"].replace(",", ""))

        if amount <= 0:
            issues.append("Invalid invoice total")

    except (ValueError, AttributeError):
        issues.append("Invalid total amount format")

    # Check duplicate invoice
    if details["invoice_number"] != "Not found":
        duplicate = Invoice.objects.filter(
            vendor__iexact=details["vendor"],
            invoice_number__iexact=details["invoice_number"]
        ).exists()

        if duplicate:
            issues.append("Duplicate invoice detected")
    
    # Check subtotal + tax = total
    amount_summary = extract_amount_summary(extracted_text)
    line_items = extract_line_items(extracted_text)
    subtotal = amount_summary["subtotal"]
    tax = amount_summary["tax"]
    total = amount_summary["total"]

    if subtotal is not None and tax is not None and total is not None:
        calculated_total = subtotal + tax

        if abs(calculated_total - total) > 0.01:
            issues.append("Subtotal and tax do not match the total")
    else:
        issues.append("Unable to verify invoice amount calculation")
    # Check line items subtotal against invoice subtotal
    if line_items and subtotal is not None:

        line_items_total = sum(
            float(item["subtotal"]) for item in line_items
        )

        if abs(line_items_total - subtotal) > 0.01:
            issues.append("Line items subtotal does not match invoice subtotal")

    elif not line_items:
        issues.append("Unable to extract line items for verification")
        # Determine status
    if issues:
        status = "Needs Human Review"
    else:
        status = "Ready for Further Verification"

    return {
        "status": status,
        "issues": issues
    }
