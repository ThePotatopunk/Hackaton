import os
from pdf2image import convert_from_path
import pytesseract

# Nombre de tu archivo PDF exacto en el repositorio
pdf_path = 'Ven_18450318.pdf'
output_dir = 'text'

os.makedirs(output_dir, exist_ok=True)

if not os.path.exists(pdf_path):
    print(f"Error: No se encuentra el archivo PDF '{pdf_path}' en el repositorio.")
    exit(1)

print(f"Convirtiendo el PDF '{pdf_path}' a imágenes...")
# Convierte cada página del PDF en una imagen temporal
images = convert_from_path(pdf_path)

custom_config = r'-l spa'

for i, img in enumerate(images):
    page_num = i + 1
    print(f"Procesando página {page_num}...")
    
    # Aplica OCR a cada página
    text = pytesseract.image_to_string(img, config=custom_config)
    
    # Guarda el texto en un archivo .txt por cada página
    output_path = os.path.join(output_dir, f"pagina_{page_num}.txt")
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(text)
        
    print(f"Guardado: pagina_{page_num}.txt")

print("¡OCR de todo el PDF completado con éxito!")
