from django.shortcuts import render
from patients.models import Patient
from rendezvous.models import RendezVous
from consultations.models import Consultation
from factures.models import Facture
from utilisateurs.models import Utilisateur
from django.contrib.auth.decorators import login_required
from django.db import models
from django.db.models.functions import ExtractMonth

def index(request):
    return render(request, 'index.html')

@login_required
def dashboard(request):
    nb_patients = Patient.objects.count()
    nb_rdv = RendezVous.objects.count()
    nb_consultations = Consultation.objects.count()
    nb_factures = Facture.objects.count()
    # Statistiques mensuelles (par mois de l'année)
    def get_monthly_counts(qs, date_field):
        counts = [0]*12
        for m in qs.annotate(month=ExtractMonth(date_field)).values('month').annotate(count=models.Count('id')):
            if m['month']:
                counts[m['month']-1] = m['count']
        return counts
    # Correction : utiliser Utilisateur pour date_naissance
    patients_monthly = get_monthly_counts(Utilisateur.objects.filter(role="patient"), 'date_naissance')
    rdv_monthly = get_monthly_counts(RendezVous.objects.all(), 'date')
    consultations_monthly = get_monthly_counts(Consultation.objects.all(), 'date')
    factures_monthly = get_monthly_counts(Facture.objects.all(), 'date_emission')
    return render(request, 'dashboard.html', {
        'nb_patients': nb_patients,
        'nb_rdv': nb_rdv,
        'nb_consultations': nb_consultations,
        'nb_factures': nb_factures,
        'patients_monthly': patients_monthly,
        'rdv_monthly': rdv_monthly,
        'consultations_monthly': consultations_monthly,
        'factures_monthly': factures_monthly,
    })