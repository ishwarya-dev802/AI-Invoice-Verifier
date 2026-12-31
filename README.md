
# AI Invoice Verifier

## Project Overview

AI Invoice Verifier is a web-based application that helps users verify invoice documents by extracting important information and identifying possible errors.

Users can upload invoice PDFs and view extracted details, amount summaries, line items, and verification results.

The system flags suspicious or incomplete invoices for human review instead of automatically approving them.

## Features

- Upload invoice PDF files.
- Extract invoice text.
- Identify vendor name, invoice number, invoice date, and total amount.
- Extract subtotal, tax, and total.
- Extract line-item details such as quantity, description, rate, and subtotal.
- Detect duplicate invoices.
- Validate subtotal and tax calculations.
- Identify missing invoice information.
- Flag mismatches for human review.

## Technologies Used

- Python
- Django
- HTML
- Regular Expressions (Regex)
- PyMuPDF
- SQLite
- VS Code

## Project Structure

```text
AI_Invoice_Verifier/
│
├── invoice_project/
├── invoices/
│   ├── templates/
│   │   └── invoices/
│   │       └── upload.html
│   ├── invoice_parser.py
│   ├── line_item_parser.py
│   ├── verification.py
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── media/
├── verification_log.md
├── manage.py
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone <your-github-repository-url>
```

2. Navigate to the project folder:

```bash
cd AI_Invoice_Verifier
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment on Windows:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install django pymupdf pillow python-dotenv
```

6. Apply database migrations:

```bash
python manage.py migrate
```

7. Start the development server:

```bash
python manage.py runserver
```

8. Open the application:

```text
http://127.0.0.1:8000/
```

## Verification Approach

The application uses rule-based validation to identify:

- Missing invoice fields.
- Duplicate invoices.
- Invalid or non-positive invoice totals.
- Subtotal and tax calculation mismatches.
- Line-item subtotal mismatches.

Invoices with detected issues are marked as "Needs Human Review".

## Design Decisions and Assumptions

- PDF text extraction is performed using PyMuPDF.
- Regular expressions are used to identify invoice fields and amounts.
- Duplicate detection uses vendor name and invoice number.
- Amount comparisons allow a small tolerance of 0.01.
- The application does not automatically approve payments.
- Flagged invoices require human verification.

## Testing

Five test scenarios have been documented in `verification_log.md`:

1. Correct invoice.
2. Duplicate invoice.
3. Subtotal mismatch.
4. Missing invoice number.
5. Missing vendor.

## Known Limitations

- Scanned PDF OCR is not implemented.
- The current parser is designed around tested invoice layouts.
- Different invoice formats may require additional parsing rules.
- AI-based extraction is not yet implemented.
- Human review is necessary before an invoice can be considered verified.

## Future Improvements

- Add OCR support for scanned invoices.
- Integrate AI-based invoice extraction.
- Support multiple invoice formats.
- Improve the review interface.
- Add manual reviewer decisions and audit history.
- Deploy the application online.

## Disclaimer

This application is a prototype for invoice verification. Its results are intended to assist human reviewers and should not be treated as automatic payment approval.
