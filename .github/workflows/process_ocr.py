import os
from pdf2image import convert_from_path
import pytesseract

output_dir = 'text'
os.makedirs(output_dir, exist_ok=True)

# Buscar automáticamente cualquier archivo .pdf en el repositorio
pdf_files = [f for f in os.listdir('.') if f.lower().endswith('.pdf')]

if not pdf_files:
    print("Error: No se encontró ningún archivo PDF en la raíz del repositorio.")
    exit(1)

# Toma el primer PDF que encuentre
pdf_path = pdf_files[0]
print(f"¡PDF encontrado con éxito: {pdf_path}!")

print(f"Convirtiendo el PDF a imágenes...")
images = convert_from_path(pdf_path)

custom_config = r'-l spa'

for i, img in enumerate(images):
    page_num = i + 1
    print(f"Procesando página {page_num}...")
    
    text = pytesseract.image_to_string(img, config=custom_config)
    
    output_path = os.path.join(output_dir, f"pagina_{page_num}.txt")
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(text)
        
    print(f"Guardado: pagina_{page_num}.txt")

print("¡OCR de todo el PDF completado con éxito!")
