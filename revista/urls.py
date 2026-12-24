from django.urls import path
from . import views

urlpatterns = [
    path('', views.revista_index, name='revista_index'),
    path('seccion/<str:seccion_slug>/', views.revista_seccion, name='revista_seccion'),
    path('<slug:slug>/', views.revista_detail, name='revista_detail'),
]