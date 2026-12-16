"""Política de senhas compartilhada pelos caminhos de provisionamento (FT-96, FT-138)."""
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import CommandError


def ensure_valid_password(password, username, origin):
    """Aplica AUTH_PASSWORD_VALIDATORS; a mensagem cita a origem, nunca a senha."""
    User = get_user_model()
    user = User.objects.filter(username=username).first() or User(username=username)
    try:
        validate_password(password, user=user)
    except ValidationError as exc:
        raise CommandError(
            f"Senha de {origin} recusada para '{username}': " + " ".join(exc.messages)
        ) from None
