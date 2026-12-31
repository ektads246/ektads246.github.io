from io import BytesIO

import pytesseract
from PIL import Image, ImageOps


class UnreadableImageError(Exception):
    pass


def open_image(image_bytes):
    try:
        image = Image.open(BytesIO(image_bytes))
        image.load()
    except (OSError, SyntaxError) as error:
        raise UnreadableImageError from error
    return image


def sharpen_for_ocr(image):
    grey = ImageOps.grayscale(image)
    enlarged = grey.resize((grey.width * 2, grey.height * 2))
    return ImageOps.autocontrast(enlarged)


def extract_text(image_bytes):
    with open_image(image_bytes) as image:
        return pytesseract.image_to_string(sharpen_for_ocr(image)).strip()