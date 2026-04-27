from django.db import migrations

GROUPS = [
    {'name': 'ci_user'},
    {'name': 'ci_scheduler'},
    {'name': 'ci_registrar'},
]


def add_group_data(apps, schema_editor):
    Group = apps.get_model('auth', 'Group')
    for group in GROUPS:
        Group.objects.create(name=group['name'])


def remove_group_data(apps, schema_editor):
    Group = apps.get_model('auth', 'Group')
    for group in GROUPS:
        db_group = Group.objects.get(name=group['name'])
        db_group.delete()


class Migration(migrations.Migration):

    dependencies = [
        ('course_info', '0003_load_student_test_data'),
    ]

    operations = [
        migrations.RunPython(add_group_data, remove_group_data),
    ]
