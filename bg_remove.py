from rembg import remove
from PIL import Image
import os

def eliminar_fondo(input_path, output_path=None):
    """
    Elimina el fondo de una imagen y guarda el resultado con fondo transparente.
    
    Parámetros:
        input_path: ruta de la imagen de entrada
        output_path: ruta de salida (si no se da, se guarda como "nombre_sin_fondo.png")
    """
    if output_path is None:
        nombre, ext = os.path.splitext(input_path)
        output_path = f"{nombre}_sin_fondo.png"
    
    # Abrir imagen
    input_img = Image.open(input_path)
    
    # Eliminar fondo (devuelve imagen con canal alpha)
    output_img = remove(input_img)
    
    # Guardar con transparencia
    output_img.save(output_path, "PNG")
    print(f"Imagen guardada en: {output_path}")

eliminar_fondo("yo.png")