from django.urls import path
from . import views

urlpatterns = [
    path('', views.noticias_list, name='noticias_list'),
    path('<slug:slug>/', views.noticia_detail, name='noticia_detail'),
]