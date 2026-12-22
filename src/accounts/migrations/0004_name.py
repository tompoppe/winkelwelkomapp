from django.db import migrations, models


def check_legacy_users(apps, schema_editor):
    # US-101 requires a real unique name. Never derive one from a private email.
    if apps.get_model("accounts", "User").objects.exists():
        raise RuntimeError("Legacy accounts need owner-supplied names before migration.")


class Migration(migrations.Migration):
    dependencies = [("accounts", "0003_roles")]
    operations = [
        migrations.RunPython(check_legacy_users, migrations.RunPython.noop),
        migrations.AddField(model_name="user", name="name_key", field=models.TextField(unique=True, editable=False)),
        migrations.AddField(model_name="user", name="email_key", field=models.TextField(unique=True, editable=False)),
        migrations.AddField(model_name="user", name="name", field=models.TextField(unique=True)),
    ]
