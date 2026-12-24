from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('revista/', include('revista.urls')),
    path('multimedia/', include('multimedia.urls')),
    path('noticias/', include('noticias.urls')),
]

# Esto permite que Django muestre las imágenes subidas en el panel de administración al estar en modo desarrollo (DEBUG = True)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
