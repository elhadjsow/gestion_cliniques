from django.shortcuts import render, redirect
from .models import Consultation
from patients.models import Patient
from utilisateurs.models import Utilisateur
from django.contrib.auth.decorators import login_required
from utilisateurs.views import role_required
from django.contrib import messages

@login_required
@role_required(["admin", "medecin"])
def liste_consultations(request):
    consultations = Consultation.objects.select_related('patient', 'medecin').all()
    return render(request, 'consultations/liste.html', {'consultations': consultations})

@login_required
@role_required(["admin", "medecin"])
def ajouter_consultation(request):
    patients = Patient.objects.select_related('utilisateur').all()
    medecins = Utilisateur.objects.filter(role="medecin")
    if request.method == 'POST':
        patient_id = request.POST.get('patient')
        medecin_id = request.POST.get('medecin')
        diagnostic = request.POST.get('diagnostic')
        notes = request.POST.get('notes')
        if not patient_id or not medecin_id or not diagnostic:
            messages.error(request, "Veuillez remplir tous les champs obligatoires.")
        else:
            try:
                patient = Patient.objects.get(id=patient_id)
                medecin = Utilisateur.objects.get(id=medecin_id, role="medecin")
                Consultation.objects.create(patient=patient, medecin=medecin, diagnostic=diagnostic, notes=notes)
                messages.success(request, "Consultation ajoutée avec succès.")
                return redirect('consultations:liste_consultations')
            except (Patient.DoesNotExist, Utilisateur.DoesNotExist):
                messages.error(request, "Patient ou médecin invalide.")
    return render(request, 'consultations/ajouter.html', {'patients': patients, 'medecins': medecins})

@login_required
@role_required(["admin", "medecin"])
def detail_consultation(request, consultation_id):
    consultation = Consultation.objects.get(id=consultation_id)
    return render(request, 'consultations/liste.html', {'consultation': consultation})
