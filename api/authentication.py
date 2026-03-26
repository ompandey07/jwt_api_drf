from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from django.utils import timezone
from .models import APIToken

class CustomTokenAuthentication(BaseAuthentication):
    keyword = 'ApiToken'

    def authenticate(self, request):
        auth = request.headers.get('Authorization')
        if not auth:
            return None
        
        parts = auth.split()
        if parts[0] != self.keyword:
            return None
            
        if len(parts) != 2:
            raise AuthenticationFailed('Invalid token header. No credentials provided.')

        token = parts[1]
        try:
            api_token = APIToken.objects.get(key=token, is_active=True)
        except APIToken.DoesNotExist:
            raise AuthenticationFailed('Invalid API Token.')

        if api_token.expires_at and api_token.expires_at < timezone.now():
            raise AuthenticationFailed('API Token has expired.')

        return (api_token.user, api_token)

    def authenticate_header(self, request):
        return self.keyword
