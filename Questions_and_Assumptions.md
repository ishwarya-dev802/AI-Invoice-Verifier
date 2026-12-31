# Questions and Assumptions

## Questions Considered

1. What if an invoice is missing important details?
   - The system flags missing vendor, invoice number, invoice date, or total amount for human review.

2. What if the invoice is uploaded more than once?
   - The system checks the vendor name and invoice number to identify duplicates.

3. What if the invoice calculations are incorrect?
   - The system checks whether subtotal + tax matches the total amount.

4. What if line items do not match the invoice subtotal?
   - The system flags the mismatch for human review.

5. What if the invoice format is different?
   - The current parser may not extract every field correctly. Such invoices require manual checking.

## Assumptions

- The current prototype primarily supports text-based PDF invoices.
- Invoice amounts use a standard decimal format.
- Vendor name and invoice number are used for duplicate detection.
- The current parser is rule-based and uses regular expressions.
- Scanned PDFs may require OCR, which is not implemented yet.
- Extracted information must be checked by a human before further processing.
- The system does not approve payments or initiate transactions.

## Design Decision

The system prioritizes safe handling over automatic approval. If required information is missing or calculations do not match, the invoice is marked **Needs Human Review**.