from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType

OPERATIONAL_APP_LABELS = ['accounts', 'core', 'auth']

GROUPS_CONFIG = {
    'Administrador': ['add', 'change', 'delete', 'view'],
    'Gerente':       ['add', 'change', 'view'],
    'Operador':      ['add', 'view'],
}


class Command(BaseCommand):
    help = 'Cria ou atualiza os 3 grupos padrão de RBAC (Administrador, Gerente, Operador).'

    def handle(self, *args, **options):
        for group_name, actions in GROUPS_CONFIG.items():
            group, created = Group.objects.get_or_create(name=group_name)
            permissions = self._collect_permissions(actions)
            group.permissions.set(permissions)
            verb = 'Criado' if created else 'Atualizado'
            self.stdout.write(
                self.style.SUCCESS(
                    f'{verb} grupo "{group_name}" com {len(permissions)} permissões.'
                )
            )

    def _collect_permissions(self, actions):
        perms = []
        content_types = ContentType.objects.filter(app_label__in=OPERATIONAL_APP_LABELS)
        for ct in content_types:
            for action in actions:
                try:
                    perms.append(
                        Permission.objects.get(codename=f'{action}_{ct.model}', content_type=ct)
                    )
                except Permission.DoesNotExist:
                    pass
        return perms
