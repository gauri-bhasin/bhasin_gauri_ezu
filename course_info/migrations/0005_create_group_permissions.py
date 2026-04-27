from django.db import migrations
from itertools import chain


def populate_groups_initialization_list(apps):
    Permission = apps.get_model('auth', 'Permission')

    instructor_permissions = Permission.objects.filter(content_type__app_label='course_info', content_type__model='instructor')
    student_permissions = Permission.objects.filter(content_type__app_label='course_info', content_type__model='student')
    course_permissions = Permission.objects.filter(content_type__app_label='course_info', content_type__model='course')
    section_permissions = Permission.objects.filter(content_type__app_label='course_info', content_type__model='section')
    semester_permissions = Permission.objects.filter(content_type__app_label='course_info', content_type__model='semester')
    registration_permissions = Permission.objects.filter(content_type__app_label='course_info', content_type__model='registration')

    perm_view_instructor = Permission.objects.get(
        content_type__app_label='course_info',
        content_type__model='instructor',
        codename='view_instructor'
    )
    perm_view_student = Permission.objects.get(
        content_type__app_label='course_info',
        content_type__model='student',
        codename='view_student'
    )
    perm_view_course = Permission.objects.get(
        content_type__app_label='course_info',
        content_type__model='course',
        codename='view_course'
    )
    perm_view_section = Permission.objects.get(
        content_type__app_label='course_info',
        content_type__model='section',
        codename='view_section'
    )
    perm_view_semester = Permission.objects.get(
        content_type__app_label='course_info',
        content_type__model='semester',
        codename='view_semester'
    )
    perm_view_registration = Permission.objects.get(
        content_type__app_label='course_info',
        content_type__model='registration',
        codename='view_registration'
    )

    ci_user_permissions = chain(
        [perm_view_instructor],
        [perm_view_student],
        [perm_view_course],
        [perm_view_section],
        [perm_view_semester],
        [perm_view_registration],
    )

    ci_scheduler_permissions = chain(
        instructor_permissions,
        course_permissions,
        section_permissions,
        semester_permissions,
        [perm_view_student],
        [perm_view_registration],
    )

    ci_registrar_permissions = chain(
        [perm_view_instructor],
        [perm_view_course],
        [perm_view_section],
        [perm_view_semester],
        student_permissions,
        registration_permissions,
    )

    groups_initialization_list = [
        {'name': 'ci_user', 'permissions': ci_user_permissions},
        {'name': 'ci_scheduler', 'permissions': ci_scheduler_permissions},
        {'name': 'ci_registrar', 'permissions': ci_registrar_permissions},
    ]

    return groups_initialization_list


def add_group_permissions_data(apps, schema_editor):
    Group = apps.get_model('auth', 'Group')
    groups_initialization_list = populate_groups_initialization_list(apps)

    for group_data in groups_initialization_list:
        group_name = group_data['name']
        group_permissions_list = group_data['permissions']

        if group_permissions_list is not None:
            db_group = Group.objects.get(name=group_name)
            db_group.permissions.set(group_permissions_list)
            db_group.save()


def remove_group_permissions_data(apps, schema_editor):
    Group = apps.get_model('auth', 'Group')
    group_names = ['ci_user', 'ci_scheduler', 'ci_registrar']

    for group_name in group_names:
        db_group = Group.objects.get(name=group_name)
        db_group.permissions.clear()
        db_group.save()


class Migration(migrations.Migration):

    dependencies = [
        ('course_info', '0004_create_groups'),
    ]

    operations = [
        migrations.RunPython(add_group_permissions_data, remove_group_permissions_data),
    ]
