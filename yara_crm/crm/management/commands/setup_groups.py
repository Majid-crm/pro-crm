from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from crm.models import Company, Project, Employee, Reminder

class Command(BaseCommand):
    help = 'Creates user groups and assigns permissions'

    def handle(self, *args, **options):
        # Define roles and their permissions
        ROLES = {
            'Admin': {
                'company': ['add', 'change', 'delete', 'view'],
                'project': ['add', 'change', 'delete', 'view'],
                'employee': ['add', 'change', 'delete', 'view'],
                'reminder': ['add', 'change', 'delete', 'view'],
            },
            'Normal User': {
                'company': ['add', 'change', 'view'],
                'project': ['add', 'change', 'view'],
                'employee': ['add', 'change', 'view'],
                'reminder': ['add', 'change', 'delete', 'view'], # Users can manage their own
            },
            'Viewer': {
                'company': ['view'],
                'project': ['view'],
                'employee': ['view'],
                'reminder': ['view'],
            }
        }

        for role_name, permissions in ROLES.items():
            group, created = Group.objects.get_or_create(name=role_name)
            group.permissions.clear()
            self.stdout.write(f'Setting up role: {role_name}')

            for model_name, perms in permissions.items():
                # Get the content type for the model
                try:
                    # model_name should match the model class name, but lowercase
                    model_class = {
                        'company': Company,
                        'project': Project,
                        'employee': Employee,
                        'reminder': Reminder
                    }[model_name]
                    content_type = ContentType.objects.get_for_model(model_class)
                except KeyError:
                    self.stderr.write(self.style.ERROR(f'Model "{model_name}" not found.'))
                    continue

                for perm_codename in perms:
                    codename = f'{perm_codename}_{model_name}'
                    try:
                        permission = Permission.objects.get(
                            content_type=content_type,
                            codename=codename
                        )
                        group.permissions.add(permission)
                        self.stdout.write(self.style.SUCCESS(f'  + Added permission: {codename}'))
                    except Permission.DoesNotExist:
                        self.stderr.write(self.style.ERROR(f'Permission "{codename}" not found.'))

        self.stdout.write(self.style.SUCCESS('Successfully set up user groups and permissions.'))
