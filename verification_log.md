# AI Invoice Verifier – Verification Log

## Testing Approach

I tested the application using two sample PDF invoices and additional controlled test scenarios through Django Shell and file uploads.

The purpose was to check whether the application extracts invoice information correctly, detects inconsistencies, and flags suspicious or incomplete invoices for human review.

## Test Results

### Test 1: Correct Invoice
- Input: Sample PDF – INV-3337.
- Vendor: DEMO - Sliced Invoices.
- Invoice Number: INV-3337.
- Subtotal: 85.00.
- Tax: 8.50.
- Total: 93.50.
- Expected Result: Invoice details extracted without calculation mismatch.
- Actual Result: Passed.
- Notes: Invoice details and line items were extracted correctly.

### Test 2: Duplicate Invoice
- Input: Same invoice uploaded again.
- Expected Result: Needs Human Review.
- Actual Result: Passed.
- Notes: Duplicate invoice detected using vendor and invoice number.

### Test 3: Subtotal Mismatch
- Input: Line-item subtotal 85.00, invoice subtotal 90.00.
- Expected Result: Needs Human Review.
- Actual Result: Passed.
- Notes: System detected that the line-item subtotal does not match the invoice subtotal.

### Test 4: Missing Invoice Number
- Input: Controlled test data with invoice number missing.
- Expected Result: Needs Human Review.
- Actual Result: Passed.
- Notes: System detected missing invoice_number.

### Test 5: Missing Vendor
- Input: Controlled test data with vendor missing.
- Expected Result: Needs Human Review.
- Actual Result: Passed.
- Notes: System detected missing vendor.

### Test 6: Second Invoice Format
- Input: BrightTech Solutions sample PDF.
- Expected Result: Extract vendor and invoice details correctly.
- Actual Result: Passed.
- Notes: Vendor, invoice details, and line items were extracted correctly.

### Test 7: Invalid File Type
- Input: TXT file uploaded instead of PDF.
- Expected Result: Reject unsupported file.
- Actual Result: Validation was tested; an application server error occurred during the upload.
- Notes: This exposed an issue in the upload error handling. A user-friendly validation response should be implemented.

### Test 8: Fake PDF File
- Input: Text file renamed with a PDF extension.
- Expected Result: Reject invalid PDF content.
- Actual Result: Invalid PDF message displayed.
- Notes: The application rejected invalid PDF content.

### Test 9: Missing Invoice Date
- Input: Controlled test data with invoice date missing.
- Expected Result: Needs Human Review.
- Actual Result: Passed.
- Notes: System detected missing invoice_date.

### Test 10: Incorrect Total Calculation
- Input: Subtotal 120.00, tax 12.00, total 150.00.
- Expected Result: Needs Human Review.
- Actual Result: Passed.
- Notes: System detected that subtotal and tax do not match the total.

## What the Application Got Wrong or Could Not Handle

- The TXT upload test exposed an unhandled server error instead of a clear validation message.
- Extraction depends on predefined patterns and may not support every invoice layout.
- Scanned PDFs cannot currently be processed because OCR is not implemented.
- Different line-item formats may not be extracted correctly.
- The application requires human review for flagged invoices.

## Known Limitations

- Extraction currently relies on PDF text and regular expressions.
- OCR support for scanned invoices is not implemented.
- Different invoice layouts may require parser improvements.
- Line-item extraction has only been tested with limited sample formats.
- AI-based extraction is not integrated.
- The application does not automatically approve payments.

## Testing Note

Tests 1 and 6 used two distinct sample PDF invoices. The remaining tests covered controlled validation scenarios through Django Shell or file uploads. These are test scenarios, not ten separate PDF invoices.


### Test: TXT file upload

- **Input:** A `.txt` file.
- **Expected result:** Reject the file with a clear validation message.
- **Actual result:** The upload caused a 500 server error.
- **Observation:** This is a known issue that needs fixing.

### Test: Fake PDF upload

- **Input:** A text file renamed with a `.txt.pdf` extension.
- **Expected result:** Reject invalid PDF content.
- **Actual result:** The application rejected it as an invalid PDF.
- **Observation:** PDF content validation worked in this test.
## Additional PDF Invoice Tests

### Test 3: CloudNest Technologies – Valid Invoice

- **Invoice number:** CN-2026-201
- **Expected:** Correct extraction of invoice details and amounts.
- **Actual:** Vendor, invoice number, date, subtotal, tax, and total extracted correctly.
- **Issue:** Unable to extract line items for verification.
- **Result:** Needs Human Review.

### Test 4: GreenLeaf Supplies – Missing Invoice Date

- **Invoice number:** GLS-2026-055
- **Expected:** Missing invoice date should be detected.
- **Actual:** Application correctly displayed "Not found" for the invoice date.
- **Issue:** Missing invoice date and inability to extract line items.
- **Result:** Needs Human Review.

### Test 5: PixelCraft Studio – Incorrect Total

- **Invoice number:** PCS-2026-118
- **Expected:** Detect the mismatch between subtotal + tax and total.
- **Actual:** Subtotal (300.00) + tax (30.00) = 330.00, but the stated total was 350.00.
- **Issue:** Application correctly flagged the amount mismatch. Line items could not be extracted.
- **Result:** Needs Human Review.

### Observation

The application successfully extracted key invoice details and detected missing information and amount mismatches in these tests. However, line-item extraction failed for all three additional PDFs. This is a known limitation that needs improvement.
