from django.contrib import admin
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('utilisateur',)
    search_fields = ('utilisateur__last_name', 'utilisateur__first_name', 'utilisateur__email')
