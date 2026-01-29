from django.shortcuts import render, redirect
from .models import Patient
from utilisateurs.models import Utilisateur
from django.contrib.auth.decorators import login_required
from utilisateurs.views import role_required
from django.contrib import messages
from datetime import date

@login_required
@role_required(["admin", "secretaire"])
def liste_patients(request):
    patients = Patient.objects.select_related('utilisateur').all()

    # Calcule l'âge moyen côté serveur pour éviter les filtres personnalisés en template
    ages = []
    today = date.today()
    for patient in patients:
        birth_date = getattr(patient.utilisateur, 'date_naissance', None) or getattr(patient, 'date_naissance', None)
        if birth_date:
            age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
            ages.append(age)

    average_age = round(sum(ages) / len(ages)) if ages else 0

    context = {
        'patients': patients,
        'average_age': average_age,
    }
    return render(request, 'patients/liste.html', context)

@login_required
@role_required(["admin", "secretaire"])
def ajouter_patient(request):
    if request.method == 'POST':
        last_name = request.POST.get('last_name')
        first_name = request.POST.get('first_name')
        email = request.POST.get('email')
        telephone = request.POST.get('telephone')
        adresse = request.POST.get('adresse')
        date_naissance = request.POST.get('date_naissance')
        if not last_name or not first_name or not email:
            messages.error(request, "Veuillez remplir tous les champs obligatoires.")
        else:
            # Générer un username unique à partir de l'email
            base_username = email.split('@')[0]
            username = base_username
            i = 1
            while Utilisateur.objects.filter(username=username).exists():
                username = f"{base_username}{i}"
                i += 1
            user = Utilisateur.objects.create(
                username=username,
                last_name=last_name,
                first_name=first_name,
                email=email,
                telephone=telephone,
                adresse=adresse,
                date_naissance=date_naissance,
                role="patient"
            )
            Patient.objects.create(utilisateur=user)
            messages.success(request, "Patient ajouté avec succès.")
            return redirect('patients:liste_patients')
    return render(request, 'patients/ajouter.html')
