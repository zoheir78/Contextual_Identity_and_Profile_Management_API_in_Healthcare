from django.contrib import admin
from .models import *


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):

    filter_horizontal = ('assigned_doctors',)

    list_display = (
        'id',
        'legal_name',
    )


admin.site.register(AdministrativeProfile)
admin.site.register(ClinicalProfile)
admin.site.register(ResearchProfile)
admin.site.register(AuditLog)