from django.contrib import admin
from .models import RendezVous

@admin.register(RendezVous)
class RendezVousAdmin(admin.ModelAdmin):
    list_display = ('patient', 'medecin', 'date', 'statut')
    list_filter = ('statut',)
    search_fields = ('patient__utilisateur__last_name', 'medecin__last_name')

# Register your models here.
