from django.db import models

class Invoice(models.Model):
    vendor = models.CharField(max_length=255)
    invoice_number = models.CharField(max_length=100)
    invoice_date = models.CharField(max_length=100)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.invoice_number