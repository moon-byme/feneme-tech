from django.db import migrations, models
from django.utils import timezone


def archive_existing_manual_routes(apps, schema_editor):
    """Marca o legado como arquivado sem excluir registros nem vínculos."""
    RouteAlternative = apps.get_model("deliveries", "RouteAlternative")
    RouteAlternative.objects.filter(is_archived=False).update(
        is_archived=True,
        archived_at=timezone.now(),
    )


def restore_manual_routes(apps, schema_editor):
    RouteAlternative = apps.get_model("deliveries", "RouteAlternative")
    RouteAlternative.objects.filter(is_archived=True).update(
        is_archived=False,
        archived_at=None,
    )


class Migration(migrations.Migration):
    dependencies = [
        ("deliveries", "0005_vincular_entregas_antigas_as_cidades"),
    ]

    operations = [
        migrations.AddField(
            model_name="routealternative",
            name="is_archived",
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name="routealternative",
            name="archived_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.RunPython(archive_existing_manual_routes, restore_manual_routes),
    ]
