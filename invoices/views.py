from .line_item_parser import extract_amount_summary, extract_line_items
from decimal import Decimal
from .models import Invoice
from .verification import verify_invoice
from .invoice_parser import extract_invoice_details
import fitz
from django.shortcuts import render
from django.conf import settings
import os
def extract_pdf_text(file_path):
    text = ""

    pdf = fitz.open(file_path)

    for page in pdf:
        text += page.get_text()

    pdf.close()

    return text
def upload_invoice(request):
    if request.method == 'POST':
        uploaded_file = request.FILES.get('invoice')
        if uploaded_file and not uploaded_file.name.lower().endswith('.pdf'):
            return render(request, 'invoices/upload.html', {
                'message': 'Invalid file type. Please upload a PDF file.'
            })
            if uploaded_file and not uploaded_file.content_type == 'application/pdf':
                return render(request, 'invoices/upload.html', {
                    'message': 'Invalid file. Please upload a valid PDF.'
    })

        if uploaded_file:
            media_path = settings.MEDIA_ROOT
            os.makedirs(media_path, exist_ok=True)

            file_path = os.path.join(media_path, uploaded_file.name)

            with open(file_path, 'wb+') as destination:
                for chunk in uploaded_file.chunks():
                    destination.write(chunk)
            try:
                pdf = fitz.open(file_path)
                pdf.close()
            except Exception:
                return render(request, 'invoices/upload.html', {
                    'message': 'Invalid PDF file. Please upload a genuine PDF.'
                })
            extracted_text = extract_pdf_text(file_path)
            
            invoice_details = extract_invoice_details(extracted_text)
            amount_summary = extract_amount_summary(extracted_text)
            line_items = extract_line_items(extracted_text)
        
            verification_result = verify_invoice(invoice_details, extracted_text)
            if verification_result["status"] == "Ready for Further Verification":

                already_exists = Invoice.objects.filter(
                    vendor__iexact=invoice_details["vendor"],
                    invoice_number__iexact=invoice_details["invoice_number"]
                ).exists()

                if not already_exists:
                    Invoice.objects.create(
                        vendor=invoice_details["vendor"],
                        invoice_number=invoice_details["invoice_number"],
                        invoice_date=invoice_details["invoice_date"],
                        total_amount=Decimal(
                            invoice_details["total_amount"].replace(",", "")
                        )
                    )
            return render(request, 'invoices/upload.html', {
                'message': 'Invoice uploaded and saved successfully!',
                'extracted_text': extracted_text,
                'invoice_details': invoice_details,
                'verification_result': verification_result,
                'amount_summary': amount_summary,
                'line_items': line_items
            })
            

    return render(request, 'invoices/upload.html')
