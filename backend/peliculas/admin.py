"""
Configuración del panel administrativo de Django para la app 'peliculas'.

Permite gestionar el catálogo de películas y consultar las recomendaciones
enviadas por los usuarios sin necesidad de instalar librerías adicionales.
"""

from django.contrib import admin
from .models import Pelicula, Recomendacion

@admin.register(Pelicula)
class PeliculaAdmin(admin.ModelAdmin):
    """Personaliza la vista de administración del catálogo de películas."""

    list_display = ('titulo', 'anio', 'subgenero', 'calificacion')
    list_filter = ('subgenero', 'anio')
    search_fields = ('titulo', 'director')

@admin.register(Recomendacion)
class RecomendacionAdmin(admin.ModelAdmin):
    """Personaliza la vista de solo lectura para fechas de recomendaciones."""

    list_display = ('titulo_sugerido', 'nombre_usuario', 'correo', 'fecha_envio')
    readonly_fields = ('fecha_envio',)
    search_fields = ('titulo_sugerido', 'nombre_usuario')
