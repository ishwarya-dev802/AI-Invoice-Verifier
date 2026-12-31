
# AI Invoice Verifier – Verification Log

## Test 1: Correct Invoice
- Input: Sample invoice (INV-3337)
- Vendor: DEMO - Sliced Invoices
- Invoice Number: INV-3337
- Subtotal: 85.00
- Tax: 8.50
- Total: 93.50
- Expected Result: No calculation mismatch
- Actual Result: Passed
- Notes: Invoice details and line items extracted correctly.

## Test 2: Duplicate Invoice
- Input: Same invoice uploaded again
- Expected Result: Needs Human Review
- Actual Result: Passed
- Notes: Duplicate invoice detected using vendor and invoice number.

## Test 3: Subtotal Mismatch
- Input: Line-item subtotal 85.00, invoice subtotal 90.00
- Expected Result: Needs Human Review
- Actual Result: Passed
- Notes: System detected line items subtotal does not match invoice subtotal.

## Test 4: Missing Invoice Number
- Input: Invoice details with invoice number missing
- Expected Result: Needs Human Review
- Actual Result: Passed
- Notes: System detected missing invoice_number.

## Test 5: Missing Vendor
- Input: Invoice details with vendor missing
- Expected Result: Needs Human Review
- Actual Result: Passed
- Notes: System detected missing vendor.

## Known Limitations
- Extraction currently relies on PDF text and regular expressions.
- Scanned PDF OCR is not implemented yet.
- Different invoice layouts may require parser improvements.
- Line-item extraction has only been tested with the sample invoice format.
- AI-based extraction is not implemented yet.
- Human review is required for flagged invoices.
## Additional Test Results (Tests 6–10)

### Test 6: Second Invoice Format
- Input: BrightTech Solutions sample PDF.
- Expected: Extract vendor and invoice details correctly.
- Actual: All fields and line items extracted correctly.
- Status: Passed.

### Test 7: Invalid File Type
- Input: TXT file.
- Expected: Reject unsupported file.
- Actual: Invalid file type message displayed.
- Status: Passed.

### Test 8: Fake PDF File
- Input: TXT file renamed with a PDF extension.
- Expected: Reject invalid PDF content.
- Actual: Invalid PDF message displayed.
- Status: Passed.

### Test 9: Missing Invoice Date
- Input: Test invoice without an invoice date.
- Expected: Needs Human Review.
- Actual: Missing invoice_date detected.
- Status: Passed.

### Test 10: Incorrect Total Calculation
- Input: Subtotal 120.00, tax 12.00, total 150.00.
- Expected: Needs Human Review.
- Actual: Subtotal and tax do not match the total.
- Status: Passed.

**Testing Note:** Tests 1 and 6 used sample PDF invoices. Other validation scenarios were tested using controlled test data through Django Shell or file uploads.