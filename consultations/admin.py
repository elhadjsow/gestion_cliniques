from django.contrib import admin
from .models import Consultation

@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ('patient', 'medecin', 'date', 'diagnostic')
    search_fields = ('patient__utilisateur__last_name', 'medecin__last_name', 'diagnostic')

# Register your models here.
