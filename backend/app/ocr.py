from io import BytesIO

import pytesseract
from PIL import Image


class UnreadableImageError(Exception):
    pass


def open_image(image_bytes):
    try:
        image = Image.open(BytesIO(image_bytes))
        image.load()
    except (OSError, SyntaxError) as error:
        raise UnreadableImageError from error
    return image


def extract_text(image_bytes):
    with open_image(image_bytes) as image:
        return pytesseract.image_to_string(image).strip()