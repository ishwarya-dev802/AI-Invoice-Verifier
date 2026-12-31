
import re

def extract_invoice_details(text):

    details = {
        "vendor": "Not found",
        "invoice_number": "Not found",
        "invoice_date": "Not found",
        "total_amount": "Not found"
    }

    # Extract vendor name after From:
    
    # Extract vendor name
    # Extract vendor name
    vendor = re.search(
        r"(?im)^\s*(?:Vendor|From)\s*:\s*(.+?)\s*$",
        text
    )

    if vendor:
        details["vendor"] = vendor.group(1).strip()

    # Extract invoice number
    invoice_no = re.search(
        r"Invoice Number\s*:?\s*([A-Z0-9\-]+)",
        text,
        re.IGNORECASE
    )

    if invoice_no:
        details["invoice_number"] = invoice_no.group(1)

    # Extract invoice date
    date = re.search(
        r"Invoice Date\s*:?\s*([A-Za-z]+\s+\d{1,2},\s*\d{4})",
        text,
        re.IGNORECASE
    )

    if date:
        details["invoice_date"] = date.group(1)

    # Extract Total Due first
    total = re.search(
        r"Total Due\s*:?\s*\$?\s*([\d,]+\.\d{2})",
        text,
        re.IGNORECASE
    )

    if not total:
        total = re.search(
            r"(?<!Sub )\bTotal\s*:?\s*\$?\s*([\d,]+\.\d{2})",
            text,
            re.IGNORECASE
        )

    if total:
        details["total_amount"] = total.group(1)

    return details



   
