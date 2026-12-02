from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="RouteCache",
            fields=[
                ("key", models.CharField(max_length=64, primary_key=True, serialize=False)),
                ("payload", models.JSONField()),
                ("created_at", models.DateTimeField()),
            ],
        ),
    ]
