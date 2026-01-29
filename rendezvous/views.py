from django.shortcuts import render, redirect
from .models import RendezVous
from patients.models import Patient
from utilisateurs.models import Utilisateur
from django.contrib.auth.decorators import login_required
from utilisateurs.views import role_required
from django.contrib import messages

@login_required
@role_required(["admin", "secretaire"])
def liste_rendezvous(request):
    rdv = RendezVous.objects.select_related('patient', 'medecin').all()
    return render(request, 'rendezvous/liste.html', {'rendezvous': rdv})

@login_required
@role_required(["admin", "secretaire"])
def ajouter_rendezvous(request):
    patients = Patient.objects.select_related('utilisateur').all()
    medecins = Utilisateur.objects.filter(role="medecin")
    if request.method == 'POST':
        patient_id = request.POST.get('patient')
        medecin_id = request.POST.get('medecin')
        date = request.POST.get('date')
        motif = request.POST.get('motif')
        if not patient_id or not medecin_id or not date:
            messages.error(request, "Veuillez remplir tous les champs obligatoires.")
        else:
            try:
                patient = Patient.objects.get(id=patient_id)
                medecin = Utilisateur.objects.get(id=medecin_id, role="medecin")
                RendezVous.objects.create(patient=patient, medecin=medecin, date=date, motif=motif)
                messages.success(request, "Rendez-vous ajouté avec succès.")
                return redirect('rendezvous:liste_rendezvous')
            except (Patient.DoesNotExist, Utilisateur.DoesNotExist):
                messages.error(request, "Patient ou médecin invalide.")
    return render(request, 'rendezvous/ajouter.html', {'patients': patients, 'medecins': medecins})

@login_required
@role_required(["admin", "secretaire"])
def confirmer_rendezvous(request, rdv_id):
    rdv = RendezVous.objects.get(id=rdv_id)
    rdv.statut = "confirmé"
    rdv.save()
    messages.success(request, "Rendez-vous confirmé.")
    return redirect('rendezvous:liste_rendezvous')

@login_required
@role_required(["admin", "secretaire"])
def annuler_rendezvous(request, rdv_id):
    rdv = RendezVous.objects.get(id=rdv_id)
    rdv.statut = "annulé"
    rdv.save()
    messages.success(request, "Rendez-vous annulé.")
    return redirect('rendezvous:liste_rendezvous')

@login_required
@role_required(["admin", "secretaire"])
def dupliquer_rendezvous(request, rdv_id):
    rdv = RendezVous.objects.get(id=rdv_id)
    new_rdv = RendezVous.objects.create(patient=rdv.patient, medecin=rdv.medecin, date=rdv.date, motif=rdv.motif)
    messages.success(request, "Rendez-vous dupliqué.")
    return redirect('rendezvous:liste_rendezvous')
