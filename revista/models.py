from django.db import models

class Articulo(models.Model):
    SECCION_CHOICES = [
        ('historia', 'Historia del bolero en Chile'),
        ('reflexiones', 'El bolero en Chile en la actualidad'),
    ]

    title = models.CharField(max_length=200, verbose_name="Título")
    slug = models.SlugField(unique=True, max_length=200)
    author = models.CharField(max_length=100, verbose_name="Autor/a")
    seccion = models.CharField(max_length=20, choices=SECCION_CHOICES, default='historia', verbose_name="Sección")
    content = models.TextField(verbose_name="Contenido")
    published_at = models.DateTimeField(verbose_name="Fecha de publicación")
    imagen = models.ImageField(upload_to='articulos/', blank=True, null=True, verbose_name="Imagen")

    class Meta:
        verbose_name = "Artículo"
        verbose_name_plural = "Artículos"
        ordering = ['-published_at']

    def __str__(self):
        return self.title