from datetime import datetime, timedelta, timezone
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import AccessToken
import requests
from .settings import base


class TokenManager:
    _instance = None
    _token = None
    _expiration = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)

        return cls._instance

    def _generate_token(self):
        try:
            response = requests.post(base.SEND_QR_URL + "auth/login", json={"systemKey": base.SECRET_KEY}, timeout=5)
            response.raise_for_status()
            data = response.json()

            expiration_time = timedelta(seconds=(base.SEND_QR_TOKEN_LIFETIME - 200))
            self._token = data["token"]
            self._expiration = datetime.now(timezone.utc) + expiration_time

        except requests.RequestException as e:
            raise Exception(f"Erro ao obter token da API: {e}")

        # token = AccessToken()
        # expiration_time = timedelta(seconds=base.SEND_QR_TOKEN_LIFETIME)
        # token.set_exp(lifetime=expiration_time)
        # self._expiration = datetime.now(timezone.utc) + expiration_time
        # self._token = str(token)
    
    def _is_token_expired(self):
        if self._expiration is None:
            return True

        return datetime.now(timezone.utc) > self._expiration

    def get_token(self):
        if self._token is None or self._is_token_expired():
            self._generate_token()

        return self._token


class ServiceTokenAPIView(APIView):
    def get(self, request):
        token_manager = TokenManager()
        service_token = token_manager.get_token()

        return Response({'token': service_token})
