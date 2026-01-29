from django.core.exceptions import PermissionDenied
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Utilisateur
from django.contrib import messages

def role_required(roles):
    def decorator(view_func):
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated or request.user.role not in roles:
                raise PermissionDenied
            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator

@login_required
def liste_utilisateurs(request):
    if request.user.role != "admin":
        return redirect('/')
    utilisateurs = Utilisateur.objects.all()
    return render(request, 'utilisateurs/liste.html', {'utilisateurs': utilisateurs})

@login_required
def ajouter_utilisateur(request):
    if request.user.role != "admin":
        return redirect('/')
    if request.method == 'POST':
        last_name = request.POST.get('last_name')
        first_name = request.POST.get('first_name')
        email = request.POST.get('email')
        role = request.POST.get('role')
        username = email.split('@')[0]
        password = Utilisateur.objects.make_random_password()
        if not last_name or not first_name or not email or not role:
            messages.error(request, "Veuillez remplir tous les champs.")
        else:
            Utilisateur.objects.create_user(
                username=username,
                password=password,
                last_name=last_name,
                first_name=first_name,
                email=email,
                role=role,
                is_active=True,
                is_staff=True if role == 'admin' else False,
                is_superuser=True if role == 'admin' else False,
            )
            messages.success(request, f"Utilisateur {last_name} {first_name} ({role}) créé avec succès. Mot de passe provisoire : {password}")
            return redirect('utilisateurs:liste_utilisateurs')
    return render(request, 'utilisateurs/ajouter.html')

@login_required
def desactiver_utilisateur(request, utilisateur_id):
    if request.user.role != "admin":
        return redirect('/')
    utilisateur = Utilisateur.objects.get(id=utilisateur_id)
    utilisateur.is_active = False
    utilisateur.save()
    messages.success(request, f"{utilisateur.get_full_name()} désactivé.")
    return redirect('utilisateurs:liste_utilisateurs')

@login_required
def activer_utilisateur(request, utilisateur_id):
    if request.user.role != "admin":
        return redirect('/')
    utilisateur = Utilisateur.objects.get(id=utilisateur_id)
    utilisateur.is_active = True
    utilisateur.save()
    messages.success(request, f"{utilisateur.get_full_name()} activé.")
    return redirect('utilisateurs:liste_utilisateurs')

@login_required
def bloquer_utilisateur(request, utilisateur_id):
    if request.user.role != "admin":
        return redirect('/')
    utilisateur = Utilisateur.objects.get(id=utilisateur_id)
    utilisateur.is_active = False
    utilisateur.save()
    messages.success(request, f"{utilisateur.get_full_name()} bloqué.")
    return redirect('utilisateurs:liste_utilisateurs')

@login_required
def debloquer_utilisateur(request, utilisateur_id):
    if request.user.role != "admin":
        return redirect('/')
    utilisateur = Utilisateur.objects.get(id=utilisateur_id)
    utilisateur.is_active = True
    utilisateur.save()
    messages.success(request, f"{utilisateur.get_full_name()} débloqué.")
    return redirect('utilisateurs:liste_utilisateurs')

@login_required
def reinitialiser_mdp(request, utilisateur_id):
    if request.user.role != "admin":
        return redirect('/')
    utilisateur = Utilisateur.objects.get(id=utilisateur_id)
    password = Utilisateur.objects.make_random_password()
    utilisateur.set_password(password)
    utilisateur.save()
    messages.success(request, f"Mot de passe réinitialisé pour {utilisateur.get_full_name()}: {password}")
    return redirect('utilisateurs:liste_utilisateurs')

@login_required
def supprimer_utilisateur(request, utilisateur_id):
    if request.user.role != "admin":
        return redirect('/')
    utilisateur = Utilisateur.objects.get(id=utilisateur_id)
    nom = utilisateur.get_full_name()
    utilisateur.delete()
    messages.success(request, f"{nom} supprimé.")
    return redirect('utilisateurs:liste_utilisateurs')

# Create your views here.
