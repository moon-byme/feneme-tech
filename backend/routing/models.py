from django.db import models


class RouteCache(models.Model):
    """Resultado por par ordenado de cidades e configuração das regras (RN-07)."""

    key = models.CharField(max_length=64, primary_key=True)
    payload = models.JSONField()
    created_at = models.DateTimeField()
