

import re


def extract_amount_summary(text):

    summary = {
        "subtotal": None,
        "tax": None,
        "total": None
    }

    # Extract subtotal
    subtotals = re.findall(
        r"\bSub\s*Total\s*:?\s*\$?\s*([\d,]+\.\d{2})",
        text,
        re.IGNORECASE
    )

    if subtotals:
        summary["subtotal"] = float(
            subtotals[-1].replace(",", "")
        )

    # Extract tax
    taxes = re.findall(
        r"\bTax\s*:?\s*\$?\s*([\d,]+\.\d{2})",
        text,
        re.IGNORECASE
    )

    if taxes:
        summary["tax"] = float(
            taxes[-1].replace(",", "")
        )

    # Extract total
    totals = re.findall(
        r"(?<!Sub )\bTotal\s*:?\s*\$?\s*([\d,]+\.\d{2})",
        text,
        re.IGNORECASE
    )

    if totals:
        summary["total"] = float(
            totals[-1].replace(",", "")
        )

    return summary



def extract_line_items(text):

    line_items = []

    lines = [line.strip() for line in text.splitlines() if line.strip()]

    for i, line in enumerate(lines):

        # Find quantity, such as 1.00
        if re.fullmatch(r'\d+(?:\.\d+)?', line):

            if i + 4 < len(lines):

                quantity = line
                description = lines[i + 1]
                rate = lines[i + 3]
                adjustment = lines[i + 4]

                if (
                    re.fullmatch(r'\$?[\d,]+\.\d{2}', rate)
                    and re.fullmatch(r'\d+(?:\.\d+)?%', adjustment)
                    and i + 5 < len(lines)
                ):

                    subtotal = lines[i + 5]

                    if re.fullmatch(r'\$?[\d,]+\.\d{2}', subtotal):

                        line_items.append({
                            "quantity": quantity,
                            "description": description,
                            "rate": rate.replace("$", "").replace(",", ""),
                            "subtotal": subtotal.replace("$", "").replace(",", "")
                        })

    return line_items



