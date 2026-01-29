from django.core.management.base import BaseCommand
from utilisateurs.models import Utilisateur

class Command(BaseCommand):
    help = 'Crée un utilisateur admin, secretaire ou medecin automatiquement.'

    def add_arguments(self, parser):
        parser.add_argument('--username', type=str, required=True)
        parser.add_argument('--password', type=str, required=True)
        parser.add_argument('--role', type=str, choices=['admin', 'secretaire', 'medecin'], required=True)
        parser.add_argument('--email', type=str, default='')

    def handle(self, *args, **options):
        username = options['username']
        password = options['password']
        role = options['role']
        email = options['email']
        if Utilisateur.objects.filter(username=username).exists():
            self.stdout.write(self.style.WARNING(f"L'utilisateur {username} existe déjà."))
            return
        user = Utilisateur.objects.create_user(
            username=username,
            password=password,
            role=role,
            email=email,
            is_active=True,
            is_staff=True if role == 'admin' else False,
            is_superuser=True if role == 'admin' else False,
        )
        self.stdout.write(self.style.SUCCESS(f"Utilisateur {username} ({role}) créé avec succès."))
