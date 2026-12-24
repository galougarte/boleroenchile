# boleroenchile.cl

Plataforma web en Django desarrollada por iniciativa propia para la difusión, investigación y archivo del bolero en Chile[cite: 3, 5].

## Estructura principal
- `boleroenchile/`: configuración del proyecto Django[cite: 5].
- `core/`: base visual (`base.html`, `home.html`, `quienes_somos.html`) y rutas principales[cite: 5].
- `revista/`: artículos, portadas y secciones editoriales[cite: 5].
- `noticias/`: actualidad y cobertura de eventos[cite: 5].
- `multimedia/`: archivo visual y registro multimedia[cite: 5].
- `static/`: hojas de estilo, logotipo y favicon[cite: 5].

## Puesta en marcha local
1. Crear y activar el entorno virtual (`venv`).
2. Instalar dependencias de Django (y `Pillow` si manejas imágenes).
3. Ejecutar migraciones: `python manage.py migrate`
4. Levantar el servidor: `python manage.py runserver`
