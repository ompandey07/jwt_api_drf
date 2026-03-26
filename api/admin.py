from django.contrib import admin
from .models import Invoice, APIToken

admin.site.register(Invoice)
admin.site.register(APIToken)
