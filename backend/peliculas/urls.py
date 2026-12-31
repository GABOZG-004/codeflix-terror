"""
Rutas de la API para la aplicación 'peliculas'.
"""

from django.urls import path
from .views import PeliculaListView, PeliculaDetailView, RecomendacionCreateView

urlpatterns = [
    path('peliculas/', PeliculaListView.as_view(), name='pelicula-list'),
    path('peliculas/<int:pk>/', PeliculaDetailView.as_view(), name='pelicula-detail'),
    path('recomendaciones/', RecomendacionCreateView.as_view(), name='recomendacion-create'),
]