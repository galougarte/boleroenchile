from django.contrib import admin
from .models import MultimediaItem

@admin.register(MultimediaItem)
class MultimediaItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'tipo', 'published_at')
    list_filter = ('tipo', 'published_at')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}