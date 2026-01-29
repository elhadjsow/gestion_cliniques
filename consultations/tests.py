from django.test import TestCase, Client
from django.urls import reverse
from utilisateurs.models import Utilisateur
from .models import Consultation
from patients.models import Patient

class ConsultationViewTests(TestCase):
    def setUp(self):
        self.medecin = Utilisateur.objects.create_user(username='med', password='medpass', role='medecin')
        self.client = Client()
        self.client.login(username='med', password='medpass')
        self.patient = Patient.objects.create(utilisateur=self.medecin)

    def test_liste_consultations_access(self):
        response = self.client.get(reverse('liste_consultations'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'consultations/liste.html')

    def test_medecins_apparition_dans_formulaire(self):
        Utilisateur.objects.create_user(username='therno', password='therno123', role='medecin', first_name='Therno', last_name='Ba')
        Utilisateur.objects.create_user(username='abou', password='abou123', role='medecin', first_name='Abou', last_name='')
        response = self.client.get(reverse('ajouter_consultation'))
        self.assertContains(response, 'Ba Therno')
        self.assertContains(response, 'Abou')
