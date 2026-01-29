from django.db import models
from consultations.models import Consultation

class Facture(models.Model):
    consultation = models.ForeignKey(Consultation, on_delete=models.CASCADE, related_name="factures")
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    date_emission = models.DateTimeField(auto_now_add=True)
    payee = models.BooleanField(default=False)
    reference_paytech = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"Facture {self.id} - {self.montant}€ - {'Payée' if self.payee else 'Non payée'}"
