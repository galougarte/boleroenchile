from django.shortcuts import render, get_object_or_404
from .models import MultimediaItem

def multimedia_index(request):
    elementos = MultimediaItem.objects.all().order_by('-published_at')
    return render(request, 'multimedia/lista.html', {
        'elementos': elementos, 
        'seccion_activa': 'todos'
    })

def multimedia_seccion(request, tipo_slug):
    elementos = MultimediaItem.objects.filter(tipo=tipo_slug).order_by('-published_at')
    nombres_tipos = dict(MultimediaItem.TIPO_CHOICES)
    tipo_nombre = nombres_tipos.get(tipo_slug, "Multimedia")
    
    return render(request, 'multimedia/lista.html', {
        'elementos': elementos, 
        'seccion_activa': tipo_slug,
        'tipo_nombre': tipo_nombre
    })

def multimedia_detail(request, slug):
    item = get_object_or_404(MultimediaItem, slug=slug)
    return render(request, 'multimedia/detalle.html', {'item': item})