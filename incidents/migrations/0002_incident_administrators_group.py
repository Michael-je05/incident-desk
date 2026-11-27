from django.db import migrations


def create_incident_administrator_group(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Group.objects.using(schema_editor.connection.alias).get_or_create(
        name="Incident Administrators"
    )


class Migration(migrations.Migration):
    dependencies = [
        ("auth", "0012_alter_user_first_name_max_length"),
        ("incidents", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(
            create_incident_administrator_group,
            migrations.RunPython.noop,
        ),
    ]
