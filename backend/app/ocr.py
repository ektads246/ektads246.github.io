from io import BytesIO

import pytesseract
from PIL import Image


def extract_text(image_bytes):
    with Image.open(BytesIO(image_bytes)) as image:
        return pytesseract.image_to_string(image).strip()