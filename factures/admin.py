from django.contrib import admin
from .models import Facture

@admin.register(Facture)
class FactureAdmin(admin.ModelAdmin):
    list_display = ('consultation', 'montant', 'date_emission', 'payee', 'reference_paytech')
    list_filter = ('payee',)
    search_fields = ('consultation__patient__utilisateur__last_name', 'reference_paytech')

# Register your models here.
