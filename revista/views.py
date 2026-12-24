from django.shortcuts import render, get_object_or_404
from .models import Articulo

def revista_index(request):
    articulos = Articulo.objects.all().order_by('-published_at')
    return render(request, 'revista/index.html', {
        'articulos': articulos, 
        'seccion_activa': 'todos'
    })

def revista_seccion(request, seccion_slug):
    articulos = Articulo.objects.filter(seccion=seccion_slug).order_by('-published_at')
    nombres_secciones = dict(Articulo.SECCION_CHOICES)
    seccion_nombre = nombres_secciones.get(seccion_slug, "Revista")
    
    return render(request, 'revista/index.html', {
        'articulos': articulos, 
        'seccion_activa': seccion_slug,
        'seccion_nombre': seccion_nombre
    })

def revista_detail(request, slug):
    articulo = get_object_or_404(Articulo, slug=slug)
    return render(request, 'revista/detalle.html', {'articulo': articulo})
