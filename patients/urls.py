from django.urls import path
from . import views

app_name = 'patients'

urlpatterns = [
    path('', views.liste_patients, name='liste_patients'),
    path('ajouter/', views.ajouter_patient, name='ajouter_patient'),
]