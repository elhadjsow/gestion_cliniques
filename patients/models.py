from django.db import models
from utilisateurs.models import Utilisateur

class Patient(models.Model):
    utilisateur = models.OneToOneField(Utilisateur, on_delete=models.CASCADE, related_name="patient_profile")
    # Les champs spécifiques sont déjà dans Utilisateur

    def __str__(self):
        return str(self.utilisateur)

# Create your models here.
