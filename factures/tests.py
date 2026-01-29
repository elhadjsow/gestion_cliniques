from django.test import TestCase, Client
from django.urls import reverse
from utilisateurs.models import Utilisateur
from .models import Facture
from consultations.models import Consultation
from patients.models import Patient

class FactureViewTests(TestCase):
    def setUp(self):
        self.secretaire = Utilisateur.objects.create_user(username='sec', password='secpass', role='secretaire')
        self.client = Client()
        self.client.login(username='sec', password='secpass')
        self.patient = Patient.objects.create(utilisateur=self.secretaire)
        self.consultation = Consultation.objects.create(patient=self.patient, medecin=self.secretaire, diagnostic='Test')
        self.facture = Facture.objects.create(consultation=self.consultation, montant=100)

    def test_liste_factures_access(self):
        response = self.client.get(reverse('liste_factures'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'factures/liste.html')
