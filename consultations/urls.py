from django.urls import path
from . import views

app_name = 'consultations'

urlpatterns = [
    path('', views.liste_consultations, name='liste_consultations'),
    path('ajouter/', views.ajouter_consultation, name='ajouter_consultation'),
    path('<int:consultation_id>/', views.detail_consultation, name='detail_consultation'),
]
