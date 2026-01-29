from django.core.management.base import BaseCommand
from utilisateurs.models import Utilisateur

class Command(BaseCommand):
    help = "Modifie le rôle du superuser en 'admin' ou 'secretaire' automatiquement."

    def add_arguments(self, parser):
        parser.add_argument('--role', type=str, choices=['admin', 'secretaire'], required=True)
        parser.add_argument('--username', type=str, default='admin')

    def handle(self, *args, **options):
        username = options['username']
        role = options['role']
        try:
            user = Utilisateur.objects.get(username=username, is_superuser=True)
            user.role = role
            user.save()
            self.stdout.write(self.style.SUCCESS(f"Rôle du superuser '{username}' modifié en '{role}'."))
        except Utilisateur.DoesNotExist:
            self.stdout.write(self.style.ERROR(f"Superuser '{username}' introuvable."))
