from django.contrib import admin
from .models import Medicament, Ordonnance, Prescription

@admin.register(Medicament)
class MedicamentAdmin(admin.ModelAdmin):
    list_display = ('nom', 'stock', 'prix_unitaire')
    search_fields = ('nom',)
    list_filter = ('stock',)

@admin.register(Ordonnance)
class OrdonnanceAdmin(admin.ModelAdmin):
    list_display = ('consultation', 'date')
    search_fields = ('consultation__patient__utilisateur__last_name',)

@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ('ordonnance', 'medicament', 'quantite')
    search_fields = ('medicament__nom',)
