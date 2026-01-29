from django.db import models
from consultations.models import Consultation

class Medicament(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    stock = models.PositiveIntegerField(default=0)
    prix_unitaire = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return self.nom

class Ordonnance(models.Model):
    consultation = models.OneToOneField(Consultation, on_delete=models.CASCADE, related_name="ordonnance")
    medicaments = models.ManyToManyField(Medicament, through="Prescription")
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ordonnance pour {self.consultation}"

class Prescription(models.Model):
    ordonnance = models.ForeignKey(Ordonnance, on_delete=models.CASCADE)
    medicament = models.ForeignKey(Medicament, on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField()
    instructions = models.TextField(blank=True)

    def __str__(self):
        return f"{self.quantite} x {self.medicament.nom}"
