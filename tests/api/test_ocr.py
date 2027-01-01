from io import BytesIO

from fastapi.testclient import TestClient
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

TEST_FILES_LOCATION = Path(__file__).parents[1] / "data"

from app.main import app

client = TestClient(app)


def upload_for_ocr(content, filename="screenshot.png"):
    return client.post("/ocr", files={"file": (filename, content)})


def test_text_from_jpeg_type_file_is_returned():
    response = upload_for_ocr((TEST_FILES_LOCATION / "text.jpg").read_bytes(), "text.jpg")

    assert "You've been pwned!" in response.json()["text"]


def test_text_from_png_type_file_is_returned():
    response = upload_for_ocr((TEST_FILES_LOCATION / "text.png").read_bytes(), "text.png")

    assert "You've been pwned!" in response.json()["text"]


def test_text_type_file_is_rejected():
    response = upload_for_ocr((TEST_FILES_LOCATION / "notes.txt").read_bytes(), "notes.txt")

    assert response.status_code == 415

def test_large_file_is_rejected():
    response = upload_for_ocr(b"0" * (5 * 1024 * 1024 + 1))

    assert response.status_code == 413

def test_empty_string_is_returned_from_image_with_no_text():
    response = upload_for_ocr((TEST_FILES_LOCATION / "cat-watching-the-mummy.png").read_bytes(), "cat-watching-the-mummy.png")

    assert response.json()["text"] == ""


def test_truncated_image_is_rejected():
    whole_image = (TEST_FILES_LOCATION / "text.png").read_bytes()
    first_half = whole_image[: len(whole_image) // 2]

    response = upload_for_ocr(first_half)

    assert response.status_code == 415