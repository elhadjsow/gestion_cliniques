from django.urls import path
from . import views

app_name = 'factures'

urlpatterns = [
    path('', views.liste_factures, name='liste_factures'),
    path('ajouter/', views.ajouter_facture, name='ajouter_facture'),
    path('<int:facture_id>/payer/', views.payer_facture, name='payer_facture'),
    path('<int:facture_id>/payer-stripe/', views.payer_stripe, name='payer_stripe'),
    path('<int:facture_id>/stripe-success/', views.stripe_success, name='stripe_success'),
    path('<int:facture_id>/stripe-cancel/', views.stripe_cancel, name='stripe_cancel'),
    path('<int:facture_id>/confirmation/', views.confirmation_paytech, name='confirmation_paytech'),
    path('<int:facture_id>/annulation/', views.annulation_paytech, name='annulation_paytech'),
    path('ipn/', views.ipn_paytech, name='ipn_paytech'),  # Endpoint pour les callbacks Paytech
]
