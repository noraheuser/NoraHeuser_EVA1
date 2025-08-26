from django.contrib import admin
from .models import Vehiculo

@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display  = ("patente", "modelo", "ano", "dueno")
    search_fields = ("patente", "modelo", "dueno")
    list_filter   = ("ano",)
