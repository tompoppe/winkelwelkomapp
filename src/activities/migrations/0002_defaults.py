"""One-time snapshot of Default provisioning.md. Preserve subsequent edits."""
from django.db import migrations


# US-201, US-301, US-305, US-306 — Seed shared task identities for eligibility and activity
# templates. Staffing defaults are copied when scheduling.
def provision(apps, schema_editor):
    activities = apps.get_model("activities", "ActivityDefinition").objects
    tasks = apps.get_model("activities", "ActivityTaskDefinition").objects
    for name, description, definitions in [
        ("Winkelopening", "Een opening van de winkel op een bepaalde dag, gedurende een vastgestelde tijd", [
            ("Receptie", "Ontvangen van de klanten in de winkel", 1),
            ("Kassa", "Bedienen van de kassa in de winkel", 1),
            ("Groenten", "Bedienen van de kassa in de winkel, openings kassa maken, kassa afsluiten", 2),
        ]),
        ("Goederen Transport", "Ophalen en afleveren van goederen voor de winkel", [
            ("Chauffeur", "Rijden met de wagen om goederen naar de winkel te brengen", 1),
            ("Bijrijder", "Helpt de chauffeur met goederen naar de winkel te brengen", 1),
        ]),
        ("Winkel Onderhoud", "Onderhoudstaken voor de winkel", [
            ("Poetsen", "Poetsen van de winkel", 1),
            ("Rekken bijvullen", "De winkel rekken bijvullen en andere voorbereiding voor een winkel opening", 1),
        ]),
    ]:
        activity, _ = activities.get_or_create(name=name, defaults={"description": description})
        for label, work, count in definitions:
            task, _ = tasks.get_or_create(
                name=label, defaults={"definition": work, "number_of_volunteers": count}
            )
            activity.tasks.add(task)


# US-201, US-301, US-305, US-306 — Provision the initial catalogue once so future edits survive
# subsequent migrations.
class Migration(migrations.Migration):
    dependencies = [("activities", "0001_initial")]
    operations = [migrations.RunPython(provision, migrations.RunPython.noop)]
