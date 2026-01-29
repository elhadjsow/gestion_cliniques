from django.test import TestCase, Client
from django.urls import reverse
from utilisateurs.models import Utilisateur
from .models import Medicament

class PharmacieViewTests(TestCase):
    def setUp(self):
        self.pharmacien = Utilisateur.objects.create_user(username='pharma', password='pharmapass', role='pharmacien')
        self.client = Client()
        self.client.login(username='pharma', password='pharmapass')
        self.medicament = Medicament.objects.create(nom='Paracetamol', stock=10, prix_unitaire=5)

    def test_liste_medicaments_access(self):
        response = self.client.get(reverse('liste_medicaments'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'pharmacie/liste.html')
