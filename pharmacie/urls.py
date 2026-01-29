from django.urls import path
from . import views

app_name = 'pharmacie'

urlpatterns = [
    path('', views.liste_medicaments, name='liste_medicaments'),
    path('ajouter/', views.ajouter_medicament, name='ajouter_medicament'),
    path('ordonnance/<int:consultation_id>/creer/', views.creer_ordonnance, name='creer_ordonnance'),
    path('modifier-stock/<int:medicament_id>/', views.modifier_stock, name='modifier_stock'),
    path('<int:medicament_id>/', views.detail_medicament, name='detail_medicament'),
    path('<int:medicament_id>/modifier/', views.modifier_medicament, name='modifier_medicament'),
    path('<int:medicament_id>/historique/', views.historique_medicament, name='historique_medicament'),
    path('<int:medicament_id>/supprimer/', views.supprimer_medicament, name='supprimer_medicament'),
    path('ajuster/<int:medicament_id>/', views.ajuster_stock, name='ajuster_stock'),
]
