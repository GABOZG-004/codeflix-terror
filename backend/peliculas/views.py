"""
Vistas de la API REST para CodeFlix (Género Terror/Horror).

Expone endpoints seguros para:
- Listar y filtrar el catálogo de películas.
- Consultar la ficha de detalle de una película por ID.
- Recibir recomendaciones de películas enviadas por usuarios.
"""

from django.db.models import Q
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .models import Pelicula, Recomendacion
from .serializers import PeliculaSerializer, RecomendacionSerializer

class PeliculaListView(generics.ListAPIView):
    """
    GET /api/peliculas/

    Devuelve el catálogo de películas de terror.
    Soporta parámetros de consulta opcionales:
    - q: búsqueda parcial por título o director (insensible a mayúsculas).
    - subgenero: filtro por subgénero (solo valores permitidos en la lista blanca).
    """

    serializer_class = PeliculaSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = Pelicula.objects.all()

        # Búsqueda segura usando el ORM (evita SQL Injection).
        query = self.request.query_params.get('q', '').strip()
        if query:
            queryset = queryset.filter(
                Q(titulo__icontains=query) | Q(director__icontains=query)  
            )

        # Validación de subgénero contra la lista blanca del modelo.
        subgenero = self.request.query_params.get('subgenero', '').strip().lower()
        subgenero_validos = {choice[0] for choice in Pelicula.SUBGENERO_CHOICES}
        if subgenero in subgenero_validos:
            queryset = queryset.filter(subgenero=subgenero)

        return queryset

class PeliculaDetailView(generics.RetrieveAPIView):
    """
    GET /api/peliculas/<id>/

    Devuelve la ficha técnica completa de una película específica.
    Responde 404 Not Found si el ID no existe.
    """

    queryset = Pelicula.objects.all()
    serializer_class = PeliculaSerializer
    permission_classes = [AllowAny]

class RecomendacionCreateView(generics.CreateAPIView):
    """
    POST /api/recomendaciones/

    Permite a los usuarios enviar recomendaciones o mensajes.
    Solo habilita el método POST para evitar que terceros lean correos guardados.
    """

    queryset = Recomendacion.objects.all()
    serializer_class = RecomendacionSerializer
    permission_classes = [AllowAny]
