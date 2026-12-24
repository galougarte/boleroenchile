import os
from PIL import Image

# Usamos tu imagen copiada para el favicon
ruta_origen = os.path.join("static", "img", "para_favicon.jpg")
ruta_destino = os.path.join("static", "img", "favicon.png")

# Abrimos la imagen
img = Image.open(ruta_origen)
ancho, alto = img.size

# Recortamos la parte central del círculo del logo
lado = int(alto * 0.58)
izquierda = (ancho - lado) // 2
arriba = int(alto * 0.12)
derecha = izquierda + lado
abajo = arriba + lado

# Ajustamos tamaño y guardamos
img_recortada = img.crop((izquierda, arriba, derecha, abajo))
img_favicon = img_recortada.resize((256, 256), Image.Resampling.LANCZOS)
img_favicon.save(ruta_destino, "PNG")

print("¡Listo! El favicon ya fue generado con éxito.")