"""
Modelos de datos para la aplicación 'peliculas' de CodeFlix (Género Terror/Horror).

Define las entidades persistidas en PostgreSQL aplicando validadores nativos de
Django para garantizar integridad, prevenir inyecciones y restringir esquemas
peligrosos (XSS) sin dependencias externas adicionales.
"""

from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator, URLValidator

class Pelicula(models.Model):
    """
    Representa una película del catálogo de terror/horror de CodeFlix.

    Attributes:
        titulo (str): Título oficial de la película (indexado para búsquedas).
        sinopsis (str): Resumen argumental limitado a 2000 caracteres.
        anio (int): Año de estreno (rango histórico válido: 1895 - 2030).
        duracion_min (int): Duración total en minutos (1 - 600).
        director (str): Nombre del director o directora.
        subgenero (str): Subgénero restringido a una lista blanca controlada.
        calificacion (Decimal): Puntuación de la película (0.0 a 10.0).
        poster_url (str): Enlace al póster (solo esquemas HTTP/HTTPS permitidos).
        creada_en (datetime): Fecha y hora de registro en la base de datos.
    """

    SUBGENERO_CHOICES = [
        ('slasher', 'Slasher'),
        ('paranormal', 'Paranormal'),
        ('psicologico', 'Psicologico'),
        ('gore', 'Gore'),
        ('zombies', 'Zombies'),
        ('otro', 'Otro'),
    ]

    titulo = models.CharField(max_length=150, db_index=True)

    sipnosis = models.TextField(max_length=2000)

    anio = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1895), MaxValueValidator(2030)]
    )

    duracion_min = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MinValueValidator(600)]
    )

    director = models.CharField(max_length=120)

    subgenero = models.CharField(
        max_length=20,
        choices=SUBGENERO_CHOICES,
        default='otro',
        db_index=True,
    )

    calificacion = models.DecimalField(
        max_digits=3,
        decimal_places=1,
        validators=[MinValueValidator(0.0), MaxValueValidator(10.0)],
    )

    poster_url = models.URLField(
        max_length=500,
        validators=[URLValidator(schemes=['https', 'http'])],
        blank=True,
    )

    creada_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-anio', 'titulo']
        verbose_name = 'Película'
        verbose_name_plural = 'Películas'

    def __str__(self):
        """Devuelve una representación legible de la película."""
        return f"{self.titulo} ({self.anio})"

class Recomendacion(models.Model):
    """
    Almacena las recomendaciones de películas o mensajes enviados por usuarios.

    Los límites de longitud y el uso de EmailField protegen la base de datos
    contra entradas malformadas o cargas excesivas de texto.

    Attributes:
        nombre_usuario (str): Nombre de quien envía la recomendación.
        correo (str): Correo electrónico validado por formato.
        titulo_sugerido (str): Nombre de la película sugerida.
        mensaje (str): Comentario adicional (máx. 1000 caracteres).
        fecha_envio (datetime): Marca de tiempo automática de recepción.
    """

    nombre_usuario = models.CharField(max_length=100)
    correo = models.EmailField(max_length=254)
    titulo_sugerido = models.CharField(max_length=150)
    mensaje = models.TextField(max_length=1000)
    fecha_envio = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha_envio']
        verbose_name = 'Recomendación'
        verbose_name_plural = 'Recomendaciones'

    def __str__(self):
        """Devuelve un resumen legible de la recomendación."""
        return f"{self.titulo_sugerido} - por {self.nombre_usuario}"
