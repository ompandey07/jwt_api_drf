from django.db import models
from django.conf import settings
import uuid

def generate_token():
    return uuid.uuid4().hex

class Invoice(models.Model):
    invoice_no = models.CharField(max_length=50, unique=True)
    customer_name = models.CharField(max_length=255)
    item_name = models.CharField(max_length=255)
    item_qty = models.DecimalField(max_digits=10, decimal_places=2)
    item_rate = models.DecimalField(max_digits=10, decimal_places=2)
    total_amount = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Calculate total amount on save just to be safe
        if self.item_qty and self.item_rate:
            self.total_amount = self.item_qty * self.item_rate
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Invoice {self.invoice_no}"

class APIToken(models.Model):
    key = models.CharField(max_length=100, unique=True, default=generate_token)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='api_tokens')
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Token for {self.user.email} - {self.key}"
