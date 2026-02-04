# predictor/admin.py
from django.contrib import admin
from .models import MaintenanceAudit

# This line makes the table visible in the Admin Panel
@admin.register(MaintenanceAudit)
class MaintenanceAuditAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'air_temp', 'rpm', 'prediction') # Columns to show
    list_filter = ('prediction',) # Add a sidebar filter