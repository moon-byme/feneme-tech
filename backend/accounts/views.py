from django.contrib.auth import get_user_model
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated
from rest_framework.serializers import ModelSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

from accounts.models import UserProfile
from accounts.permissions import IsGestor
from accounts.serializers import FenemeTokenObtainPairSerializer

User = get_user_model()

class FenemeLoginView(TokenObtainPairView):
    serializer_class = FenemeTokenObtainPairSerializer

class DriverOptionSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username"]

class DriverListView(generics.ListAPIView):
    serializer_class = DriverOptionSerializer
    permission_classes = [IsAuthenticated, IsGestor]

    def get_queryset(self):
        return User.objects.filter(
            is_active=True,
            profile__role=UserProfile.Role.MOTORISTA,
        ).order_by("username")


class LogoutView(APIView):
    """Revoga o refresh token da sessão autenticada sem invalidar o access já emitido."""

    permission_classes = [IsAuthenticated]

    def post(self, request):
        if not isinstance(request.data, dict):
            return Response(
                {"detail": "Informe um refresh token válido."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        raw_refresh = request.data.get("refresh")
        if not isinstance(raw_refresh, str) or not raw_refresh.strip():
            return Response(
                {"detail": "Informe um refresh token válido."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            refresh = RefreshToken(raw_refresh)
        except (TokenError, TypeError, ValueError):
            return Response(
                {"detail": "Refresh token inválido, expirado ou já revogado."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if str(refresh.get("user_id")) != str(request.user.pk):
            return Response(
                {"detail": "Refresh token inválido para esta sessão."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            refresh.blacklist()
        except TokenError:
            return Response(
                {"detail": "Refresh token inválido, expirado ou já revogado."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(status=status.HTTP_204_NO_CONTENT)
