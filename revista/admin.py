from django.contrib import admin
from .models import Articulo

@admin.register(Articulo)
class ArticuloAdmin(admin.ModelAdmin):
    list_display = ('title', 'seccion', 'author', 'published_at')
    list_filter = ('seccion', 'published_at')
    search_fields = ('title', 'content')
    prepopulated_fields = {'slug': ('title',)}