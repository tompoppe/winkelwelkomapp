"""BR-010 / US-111: no implicit inheritance between application roles."""
from django.db import migrations


def provision(apps, schema_editor):
    User = apps.get_model("accounts", "User")
    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")
    content_type, _ = apps.get_model("contenttypes", "ContentType").objects.get_or_create(
        app_label="accounts", model="user"
    )
    grants = {
        "Volunteer": {"personal", "directory", "schedule"},
        "Coordinator": {"assist", "directory", "schedule"},
        "Administrator": {"manage_accounts"},
    }
    for role, codes in grants.items():
        group, _ = Group.objects.get_or_create(name=role)
        for code, name in User._meta.permissions:
            if code in codes:
                permission, _ = Permission.objects.get_or_create(
                    content_type=content_type, codename=code, defaults={"name": name}
                )
                group.permissions.add(permission)


class Migration(migrations.Migration):
    dependencies = [("accounts", "0002_profiles")]
    operations = [migrations.RunPython(provision, migrations.RunPython.noop)]
