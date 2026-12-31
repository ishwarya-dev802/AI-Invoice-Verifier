
# AI Invoice Verifier: Ishwarya Nimmakayala

## The problem, in my words

Invoices may contain missing information, incorrect amounts, duplicate entries, or mismatched calculations. These errors can lead to incorrect payments.

I built a Django web application that extracts important invoice details, checks the information, and flags suspicious or incomplete invoices for human review.

The application does not automatically approve payments. It helps users identify potential issues before proceeding.

## Questions I asked (and the answers), and questions I'd still ask

I considered the following questions while building the application:

- Should an invoice with missing information be accepted?  
  **Decision:** No. It should be flagged for human review.
- Should duplicate invoices be identified?  
  **Decision:** Yes. The application checks for previously recorded invoices.
- Should the application automatically approve payments?  
  **Decision:** No. Final verification should involve a human.

**Questions I'd still ask:**
- Should scanned invoices and image-based PDFs also be supported?
- What additional invoice formats and validation rules should be supported?
- Should the application integrate with an existing accounting or payment system?

## Assumptions I made

- Users upload PDF invoices.
- Invoices contain readable text.
- Important invoice details can be extracted using predefined patterns.
- Subtotal, tax, and total values should be mathematically consistent.
- Incomplete or suspicious invoices require human review.
- The application is a verification aid, not an automatic payment approval system.

## What I built and how to run it

### Features

- Upload invoice PDF files.
- Extract vendor name, invoice number, invoice date, and total amount.
- Extract subtotal, tax, and line-item details.
- Detect duplicate invoices.
- Validate subtotal and tax calculations.
- Identify missing invoice information.
- Flag mismatches for human review.

### Technologies used

- Python
- Django
- HTML
- Regular Expressions (Regex)
- PyMuPDF
- SQLite

### Project structure

```text
AI_Invoice_Verifier/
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
├── Questions_and_Assumptions.md
├── AI_Workflow.md
├── verification_log.md
├── requirements.txt
├── manage.py
└── README.md
```

### Installation and setup

1. Clone the repository:

```bash
git clone https://github.com/ishwarya-dev802/AI-Invoice-Verifier.git
```

2. Navigate to the project folder:

```bash
cd AI-Invoice-Verifier
```

3. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a `.env` file in the project root and add a Django secret key:

```text
SECRET_KEY=your_django_secret_key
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

## How I checked it works

## How I checked it works

I tested the application using two sample PDF invoices and additional controlled test scenarios.

The tests covered:
- Correct invoice extraction.
- Duplicate invoice detection.
- Missing invoice number, vendor, and date.
- Incorrect total amount.
- Subtotal mismatch.
- Invalid file upload (`.txt`).
- Invalid PDF content (`.txt.pdf`).

I compared extracted details and calculated amounts against the original invoice data. I also checked whether errors were correctly flagged for human review.

One TXT upload test resulted in a server error. This is documented as a known issue in `verification_log.md`.

Detailed test results are documented in `verification_log.md`.
## How I used AI tools

I used ChatGPT as a development assistant to understand requirements, plan the Django application, work through Python logic, debug errors, and improve documentation.

I reviewed the suggested code, implemented changes in my project, and tested the application locally.

The current invoice extraction and verification logic is rule-based using Python and regular expressions. No external AI model or AI API is integrated into the application.

More details are available in `AI_Workflow.md`.

## What I'd do next with more time

- Add OCR support for scanned invoices.
- Improve extraction for different invoice layouts.
- Add more comprehensive validation rules.
- Introduce automated unit and integration tests.
- Improve security and deploy the application.
- Explore AI-assisted extraction while retaining human verification.

## Demo

[Watch the 3–5 minute demo video](https://drive.google.com/file/d/1DRHoUeniDVFZd5Ab7HoVReijIUtCGz96/view?usp=sharing)

## GitHub Repository

https://github.com/ishwarya-dev802/AI-Invoice-Verifier
