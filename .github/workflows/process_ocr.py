import os
from PIL import Image
import pytesseract

image_dir = 'images'
output_dir = 'text'
custom_config = r'-l spa'

for filename in os.listdir(image_dir):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.tiff', '.bmp')):
        image_path = os.path.join(image_dir, filename)
        try:
            img = Image.open(image_path)
            text = pytesseract.image_to_string(img, config=custom_config)
            
            base_name = os.path.splitext(filename)[0]
            output_path = os.path.join(output_dir, f"{base_name}.txt")
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(text)
            print(f"OCR listo para: {filename}")
        except Exception as e:
            print(f"Error: {e}")
