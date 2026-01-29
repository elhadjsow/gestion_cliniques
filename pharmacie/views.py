from django.shortcuts import render, redirect, get_object_or_404
from .models import Medicament, Ordonnance, Prescription
from consultations.models import Consultation
from django.contrib.auth.decorators import login_required
from utilisateurs.views import role_required
from django.contrib import messages

@login_required
@role_required(["admin", "pharmacien"])
def liste_medicaments(request):
    medicaments = Medicament.objects.all()
    total_value = sum(medicament.stock * medicament.prix_unitaire for medicament in medicaments)
    context = {
        'medicaments': medicaments,
        'total_value': total_value,
    }
    return render(request, 'pharmacie/liste.html', context)

@login_required
@role_required(["admin", "pharmacien"])
def ajouter_medicament(request):
    if request.method == 'POST':
        nom = request.POST.get('nom')
        description = request.POST.get('description', '')
        stock = request.POST.get('stock', 0)
        prix_unitaire = request.POST.get('prix_unitaire', 0)
        
        if not nom or not prix_unitaire:
            messages.error(request, "Veuillez remplir tous les champs obligatoires.")
        else:
            try:
                Medicament.objects.create(
                    nom=nom,
                    description=description,
                    stock=int(stock),
                    prix_unitaire=float(prix_unitaire)
                )
                messages.success(request, "Médicament ajouté avec succès.")
                return redirect('pharmacie:liste_medicaments')
            except Exception as e:
                messages.error(request, f"Erreur : {e}")
    return render(request, 'pharmacie/ajouter.html')

@login_required
@role_required(["admin", "medecin"])
def creer_ordonnance(request, consultation_id):
    consultation = Consultation.objects.get(id=consultation_id)
    if request.method == 'POST':
        ordonnance = Ordonnance.objects.create(consultation=consultation)
        medicaments_ids = request.POST.getlist('medicaments')
        for med_id in medicaments_ids:
            quantite = request.POST.get(f'quantite_{med_id}', 1)
            instructions = request.POST.get(f'instructions_{med_id}', '')
            Prescription.objects.create(
                ordonnance=ordonnance,
                medicament_id=med_id,
                quantite=quantite,
                instructions=instructions
            )
        return redirect('consultations:liste_consultations')
    medicaments = Medicament.objects.all()
    return render(request, 'pharmacie/creer_ordonnance.html', {'consultation': consultation, 'medicaments': medicaments})

@login_required
@role_required(["admin", "pharmacien"])
def modifier_stock(request, medicament_id):
    medicament = get_object_or_404(Medicament, id=medicament_id)
    if request.method == 'POST':
        action = request.POST.get('action')
        quantite = int(request.POST.get('quantite', 0))
        if action == 'ajout':
            medicament.stock += quantite
            messages.success(request, f"Stock augmenté de {quantite} unités.")
        elif action == 'retrait':
            if quantite > medicament.stock:
                messages.error(request, "Quantité supérieure au stock disponible.")
            else:
                medicament.stock -= quantite
                messages.success(request, f"Stock diminué de {quantite} unités.")
        medicament.save()
        return redirect('pharmacie:liste_medicaments')
    return render(request, 'pharmacie/modifier_stock.html', {'medicament': medicament})

@login_required
@role_required(["admin", "pharmacien"])
def detail_medicament(request, medicament_id):
    medicament = get_object_or_404(Medicament, id=medicament_id)
    return render(request, 'pharmacie/liste.html', {'medicament': medicament})

@login_required
@role_required(["admin", "pharmacien"])
def modifier_medicament(request, medicament_id):
    medicament = get_object_or_404(Medicament, id=medicament_id)
    if request.method == 'POST':
        medicament.nom = request.POST.get('nom', medicament.nom)
        medicament.description = request.POST.get('description', medicament.description)
        medicament.prix_unitaire = request.POST.get('prix_unitaire', medicament.prix_unitaire)
        medicament.save()
        messages.success(request, "Médicament modifié.")
        return redirect('pharmacie:liste_medicaments')
    return render(request, 'pharmacie/ajouter.html', {'medicament': medicament})

@login_required
@role_required(["admin", "pharmacien"])
def historique_medicament(request, medicament_id):
    medicament = get_object_or_404(Medicament, id=medicament_id)
    return render(request, 'pharmacie/liste.html', {'medicament': medicament})

@login_required
@role_required(["admin", "pharmacien"])
def supprimer_medicament(request, medicament_id):
    medicament = get_object_or_404(Medicament, id=medicament_id)
    medicament.delete()
    messages.success(request, "Médicament supprimé.")
    return redirect('pharmacie:liste_medicaments')

@login_required
@role_required(["admin", "pharmacien"])
def ajuster_stock(request, medicament_id):
    return modifier_stock(request, medicament_id)
