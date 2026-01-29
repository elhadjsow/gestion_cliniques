from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

app_name = 'utilisateurs'

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
    path('', views.liste_utilisateurs, name='liste_utilisateurs'),
    path('ajouter/', views.ajouter_utilisateur, name='ajouter_utilisateur'),
    path('<int:utilisateur_id>/desactiver/', views.desactiver_utilisateur, name='desactiver_utilisateur'),
    path('<int:utilisateur_id>/activer/', views.activer_utilisateur, name='activer_utilisateur'),
    path('<int:utilisateur_id>/bloquer/', views.bloquer_utilisateur, name='bloquer_utilisateur'),
    path('<int:utilisateur_id>/debloquer/', views.debloquer_utilisateur, name='debloquer_utilisateur'),
    path('<int:utilisateur_id>/reinitialiser-mdp/', views.reinitialiser_mdp, name='reinitialiser_mdp'),
    path('<int:utilisateur_id>/supprimer/', views.supprimer_utilisateur, name='supprimer_utilisateur'),
]