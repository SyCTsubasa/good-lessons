from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html
from .models import Perfil, Clase

@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ['nombre_completo', 'tipo', 'carrera', 'año_entrada']
    list_filter = ['tipo', 'carrera']
    search_fields = ['nombre_completo', 'usuario__username', 'carrera']

@admin.register(Clase)
class ClaseAdmin(admin.ModelAdmin):
    list_display = ['materia', 'profesor', 'precio_hora', 'modalidad', 'activa', 'ver_en_sitio']
    list_filter = ['modalidad', 'nivel', 'activa']
    search_fields = ['materia', 'descripcion', 'profesor__username']
    
    def ver_en_sitio(self, obj):
        return format_html('<a href="/" target="_blank">Ver sitio</a>')
    ver_en_sitio.short_description = 'Acciones'