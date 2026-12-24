from django.shortcuts import render, get_object_or_404
from .models import Noticia

def noticias_list(request):
    noticias = Noticia.objects.all()
    return render(request, 'noticias/lista.html', {'noticias': noticias})

def noticia_detail(request, slug):
    noticia = get_object_or_404(Noticia, slug=slug)
    return render(request, 'noticias/detalle.html', {'noticia': noticia})