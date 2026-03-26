from rest_framework import serializers
from .models import Invoice, APIToken

class InvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        fields = '__all__'
        read_only_fields = ['total_amount', 'created_at']

class APITokenSerializer(serializers.ModelSerializer):
    class Meta:
        model = APIToken
        fields = ['id', 'key', 'created_at', 'expires_at', 'is_active']
        read_only_fields = ['id', 'key', 'created_at']
