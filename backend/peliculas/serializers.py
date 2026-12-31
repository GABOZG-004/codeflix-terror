"""
Serializadores de Django REST Framework para la app 'peliculas'.

Transforman las instancias de PostgreSQL en respuestas JSON y validan
las entradas del usuario para prevenir datos inválidos o vacíos.
"""

from rest_framework import serializers
from .models import Pelicula, Recomendacion

class PeliculaSerializer(serializers.ModelSerializer):
    """
    Serializador de solo lectura para exponer el catálogo y detalle de películas.
    """

    subgenero_display = serializers.CharField(
        source='get_subgenero_display',
        read_only=True,
    )

    class Meta:
        model = Pelicula
        fields = [
            'id',
            'titulo',
            'sinopsis',
            'anio',
            'duracion_min',
            'director',
            'subgenero',
            'subgenero_display',
            'calificacion',
            'poster_url',
        ]
        read_only_fields = fields

class RecomendacionSerializer(serializers.ModelSerializer):
    """
    Serializador para validar y registrar recomendaciones de usuarios.

    Aplica limpieza de espacios en blanco y validación de longitud mínima
    para evitar registros vacíos o spam básico.
    """

    class Meta:
        model = Recomendacion
        fields = [
            'id',
            'nombre_usuario',
            'correo',
            'titulo_sugerido',
            'mensaje',
            'fecha_envio',
        ]
        read_only_fields = ['id', 'fecha_envio']

    def validate_nombre_usuario(self, value):
        cleaned = value.strip()
        if len(cleaned) < 2:
            raise serializers.ValidationError('El nombre debe tener al menos 2 caracteres')
        return cleaned

    def validate_titulo_sugerido(self, value):
        cleaned = value.strip()
        if len(cleaned) < 2:
            raise serializers.ValidationError('Ingresa un título válido.')
        return cleaned

    def validate_mensaje(self, value):
        cleaned = value.strip()
        if len(cleaned) < 10:
            raise serializers.ValidationError('El mensaje debe tener al menos 10 caracteres.')
        return cleaned

