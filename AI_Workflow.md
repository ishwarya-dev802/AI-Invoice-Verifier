# AI Workflow Documentation

## Project: AI Invoice Verifier

### AI Tool Used
ChatGPT (OpenAI)

### Purpose of AI Assistance
ChatGPT was used as a development assistant throughout the project to understand requirements, plan implementation, debug issues, and improve the invoice verification workflow.

### Areas Where AI Assisted

1. **Requirement Understanding**
   - Breaking down the invoice verification problem.
   - Identifying important invoice fields and validation requirements.
   - Understanding why uncertain invoices should be flagged for human review.

2. **Project Development**
   - Guidance on setting up a Django project and application.
   - Assistance with PDF text extraction using PyMuPDF.
   - Guidance on extracting invoice details using Python regular expressions.
   - Assistance with line-item and amount-summary extraction.

3. **Verification Logic**
   - Implementing missing-field checks.
   - Detecting duplicate invoices.
   - Checking subtotal, tax, and total calculations.
   - Comparing line-item subtotals with invoice subtotals.
   - Flagging invoices requiring human review.

4. **Debugging and Improvements**
   - Troubleshooting Django configuration issues.
   - Improving vendor extraction to support different invoice formats.
   - Validating uploaded PDF files.
   - Managing dependencies and environment variables.
   - Preparing the project for GitHub.

### Human Verification and Decision-Making

AI-generated suggestions were reviewed and tested during development. The developer ran the application, uploaded sample invoices, checked extracted values, and verified the results.

### Testing Performed

The application was tested for:
- Correct invoice extraction.
- Duplicate invoice detection.
- Missing invoice fields.
- Subtotal mismatch.
- Incorrect total calculations.
- Invalid file uploads.
- Different invoice formats.

### Important Design Decision

The system does not automatically approve or process payments. Invoices with missing information, duplicate records, or calculation discrepancies are flagged for human review.

### Limitations

- Current extraction is primarily rule-based.
- Scanned PDF OCR is not implemented.
- Different invoice layouts may require additional parsing rules.
- Human review is required before payment decisions.

### Developer Responsibility

The developer implemented, executed, tested, and reviewed the application with AI assistance. AI was used as a supporting tool, not as a replacement for testing or human decision-making.