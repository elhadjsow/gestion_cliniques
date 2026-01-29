from django.test import TestCase, Client
from django.urls import reverse
from utilisateurs.models import Utilisateur
from .models import RendezVous
from patients.models import Patient

class RendezVousViewTests(TestCase):
    def setUp(self):
        self.secretaire = Utilisateur.objects.create_user(username='sec', password='secpass', role='secretaire')
        self.client = Client()
        self.client.login(username='sec', password='secpass')
        self.patient = Patient.objects.create(utilisateur=self.secretaire)

    def test_liste_rendezvous_access(self):
        response = self.client.get(reverse('liste_rendezvous'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'rendezvous/liste.html')
