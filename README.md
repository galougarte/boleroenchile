# boleroenchile.cl

Plataforma web en Django desarrollada por iniciativa propia para la difusión, investigación y archivo del bolero en Chile.

## Estructura principal
- `boleroenchile/`: configuración del proyecto Django.
- `core/`: base visual (`base.html`, `home.html`, `quienes_somos.html`) y rutas principales.
- `revista/`: artículos, portadas y secciones editoriales.
- `noticias/`: actualidad y cobertura de eventos.
- `multimedia/`: archivo visual y registro multimedia.
- `static/`: hojas de estilo, logotipo y favicon.

## Puesta en marcha local
1. Crear y activar el entorno virtual (`venv`).
2. Instalar dependencias de Django (y `Pillow` si manejas imágenes).
3. Ejecutar migraciones: `python manage.py migrate`
4. Levantar el servidor: `python manage.py runserver`
