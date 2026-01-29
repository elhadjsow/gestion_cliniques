from django.db import models
from utilisateurs.models import Utilisateur
from patients.models import Patient

class RendezVous(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="rendezvous")
    medecin = models.ForeignKey(Utilisateur, on_delete=models.CASCADE, limit_choices_to={"role": "medecin"})
    date = models.DateTimeField()
    motif = models.CharField(max_length=255)
    statut = models.CharField(max_length=50, default="en attente")

    def __str__(self):
        return f"{self.patient} avec {self.medecin} le {self.date}"
