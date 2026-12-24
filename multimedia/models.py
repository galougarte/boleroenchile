from django.db import models

class MultimediaItem(models.Model):
    TIPO_CHOICES = [
        ('imagen', 'Imágenes'),
        ('video', 'Videos'),
    ]

    tipo = models.CharField(
        max_length=20, 
        choices=TIPO_CHOICES, 
        default='imagen',
        verbose_name="Subsección"
    )
    title = models.CharField(max_length=200, verbose_name="Título")
    slug = models.SlugField(unique=True, max_length=200)
    
    # Campos multimedia
    imagen = models.ImageField(upload_to='multimedia/imagenes/', blank=True, null=True, verbose_name="Fotografía")
    url_externa = models.URLField(blank=True, null=True, verbose_name="Enlace externo (YouTube, etc.)")
    archivo = models.FileField(upload_to='multimedia/archivos/', blank=True, null=True, verbose_name="Archivo local (Audio/Video)")
    
    description = models.TextField(blank=True, null=True, verbose_name="Descripción")
    published_at = models.DateTimeField(verbose_name="Fecha de publicación")

    def __str__(self):
        return f"[{self.get_tipo_display()}] {self.title}"