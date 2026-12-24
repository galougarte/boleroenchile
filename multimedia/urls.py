from django.urls import path
from . import views

urlpatterns = [
    path('', views.multimedia_index, name='multimedia_list'),
    path('seccion/<str:tipo_slug>/', views.multimedia_seccion, name='multimedia_seccion'),
    path('<slug:slug>/', views.multimedia_detail, name='multimedia_detail'),
]