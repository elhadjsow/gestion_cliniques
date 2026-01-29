from django.test import TestCase, Client
from django.urls import reverse
from utilisateurs.models import Utilisateur
from .models import Patient

class PatientViewTests(TestCase):
    def setUp(self):
        self.admin = Utilisateur.objects.create_user(username='admin', password='adminpass', role='admin')
        self.client = Client()
        self.client.login(username='admin', password='adminpass')

    def test_liste_patients_access(self):
        response = self.client.get(reverse('liste_patients'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'patients/liste.html')

    def test_ajouter_patient_form(self):
        data = {
            'last_name': 'Doe',
            'first_name': 'John',
            'email': 'john@example.com',
        }
        response = self.client.post(reverse('ajouter_patient'), data)
        self.assertRedirects(response, reverse('liste_patients'))
        self.assertTrue(Patient.objects.filter(utilisateur__email='john@example.com').exists())
