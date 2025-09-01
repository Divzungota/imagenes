from PIL import Image
import cv2
import numpy as np
import os
# === CONFIGURACIÓN INICIAL ===
# Cambia la ruta a una imagen o el nombre de tu imagen.
# Ejemplo de Google Colab: image_path = "/content/tarjeta.jpg"
# Ejemplo de Imagen local en Visual Code: image_path = "tarjeta.jpg"
# Ejemplo de sitio web: image_path = “www.imagenesgratis.com/tarjeta.jpg"
image_path = "/content/tarjeta.jpg"
# Cargar la imagen
original_img = cv2.imread(image_path)
# Validar si la imagen se cargo correctamente:
if original_img is None:
 print(f"Error: No se cargo la imagen o la ubicación es incorrecta {image_path}")
else:
# --- VARIABLES IMPORTANTES ---
# Porcentaje de cambio de tamaño
# 100 = mismo tamaño, >100 aumenta, <100 reduce
scale_percent = 200

# Calidad al guardar (solo para JPG)
# 1 a 100
jpg_quality = 100
# Formato de salida: "jpg" o "png"
format_choice = "jpg"
# === PROCESAMIENTO ===
# Calcular nuevo tamaño
width = int(original_img.shape[1] * scale_percent / 100)
height = int(original_img.shape[0] * scale_percent / 100)
dim = (width, height)
# Escalar imagen
if scale_percent > 100:
 interpolation = cv2.INTER_CUBIC
else:
 interpolation = cv2.INTER_AREA
 resized_img = cv2.resize(original_img, dim, interpolation=interpolation)
# Aplicar filtro de nitidez
 sharpen_kernel = np.array([[-1, -1, -1],
 [-1, 9, -1],
 [-1, -1, -1]])
sharpened_img = cv2.filter2D(resized_img, -1, sharpen_kernel)
# Guardar imagen final
output_path = f"imagen_resultado.{format_choice}"
if format_choice == "jpg":
 cv2.imwrite(output_path, sharpened_img, [cv2.IMWRITE_JPEG_QUALITY, jpg_quality])
else:
 cv2.imwrite(output_path, sharpened_img, [cv2.IMWRITE_PNG_COMPRESSION, 3])
 print(f"Imagen guardada como {output_path}")
