from django.db import models
from patients.models import Patient
from utilisateurs.models import Utilisateur

class Consultation(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="consultations")
    medecin = models.ForeignKey(Utilisateur, on_delete=models.CASCADE, limit_choices_to={"role": "medecin"})
    date = models.DateTimeField(auto_now_add=True)
    diagnostic = models.TextField()
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"Consultation de {self.patient} par {self.medecin} le {self.date}"
