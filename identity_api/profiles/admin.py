from django.contrib import admin
from .models import *


admin.site.register(Patient)
admin.site.register(AdministrativeProfile)
admin.site.register(ClinicalProfile)
admin.site.register(ResearchProfile)
admin.site.register(AuditLog)