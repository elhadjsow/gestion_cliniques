from django.urls import path
from . import views

app_name = 'rendezvous'

urlpatterns = [
    path('', views.liste_rendezvous, name='liste_rendezvous'),
    path('ajouter/', views.ajouter_rendezvous, name='ajouter_rendezvous'),
    path('<int:rdv_id>/confirmer/', views.confirmer_rendezvous, name='confirmer_rendezvous'),
    path('<int:rdv_id>/annuler/', views.annuler_rendezvous, name='annuler_rendezvous'),
    path('<int:rdv_id>/dupliquer/', views.dupliquer_rendezvous, name='dupliquer_rendezvous'),
]
