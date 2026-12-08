from django.db import migrations
from django.utils import timezone


def archive_remaining_manual_routes(apps, schema_editor):
    """Arquiva alternativas criadas durante a janela de transição da FT-119."""
    RouteAlternative = apps.get_model("deliveries", "RouteAlternative")
    RouteAlternative.objects.filter(is_archived=False).update(
        is_archived=True,
        archived_at=timezone.now(),
    )


class Migration(migrations.Migration):
    dependencies = [
        ("deliveries", "0007_archivar_trajetos_manuais"),
    ]

    operations = [
        # Reversão intencionalmente não reativa o legado: os dados permanecem arquivados.
        migrations.RunPython(archive_remaining_manual_routes, migrations.RunPython.noop),
    ]
}
