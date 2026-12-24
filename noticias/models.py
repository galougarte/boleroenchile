from django.db import models

class Noticia(models.Model):
    title = models.CharField(max_length=200, verbose_name="Titular")
    slug = models.SlugField(unique=True, max_length=200)
    bajada = models.TextField(blank=True, verbose_name="Bajada o resumen breve")
    contenido = models.TextField(verbose_name="Cuerpo de la noticia")
    imagen = models.ImageField(upload_to='noticias/', blank=True, null=True, verbose_name="Imagen principal")
    published_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de publicación")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Noticia"
        verbose_name_plural = "Noticias"
        ordering = ['-published_at']