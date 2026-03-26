from rest_framework import viewsets, permissions
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import Invoice, APIToken
from .serializers import InvoiceSerializer, APITokenSerializer
from .authentication import CustomTokenAuthentication

class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.all().order_by('-created_at')
    serializer_class = InvoiceSerializer

    def get_authenticators(self):
        """
        GET requests can be public, POST/PUT/PATCH/DELETE require CustomTokenAuthentication.
        """
        if self.request.method in permissions.SAFE_METHODS:
            return []
        return [CustomTokenAuthentication()]

    def get_permissions(self):
        if self.request.method in permissions.SAFE_METHODS:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

class ManageTokenViewSet(viewsets.ModelViewSet):
    serializer_class = APITokenSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return APIToken.objects.filter(user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
