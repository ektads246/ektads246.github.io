from pathlib import Path

import pytest
from playwright.sync_api import expect

OCR_API = "https://ektads246-github-io.onrender.com/ocr"

CORS = {"Access-Control-Allow-Origin": "*"}
SCREENSHOT = Path(__file__).parents[1] / "data" / "text.jpg"

def fake_ocr(page, body, status=200):
    page.route(OCR_API, lambda route: route.fulfill(json=body, status=status, headers=CORS))

def upload_screenshot(page):
    page.goto("/demos/screenshot-reader/")
    page.locator("#file-input").set_input_files(SCREENSHOT)

@pytest.mark.parametrize(
    ("status", "body", "message"),
    [
        (200, {"text": "You've been pwned!"}, "You've been pwned!"),
        (200, {"text": ""}, "No text found."),
        (415, {"detail": "File is not a readable image"}, "File is not a readable image"),
    ],
)
def test_text_from_image_shown_when_image_has_text_and_error_is_shown_when_image_is_not_readable(page, status, body, message):
    fake_ocr(page, body, status)

    upload_screenshot(page)

    expect(page.locator("#result")).to_have_text(message)


def test_unavailable_message_is_shown_when_ocr_service_is_unavailable(page):
    page.route(OCR_API, lambda route: route.abort())

    upload_screenshot(page)

    expect(page.locator("#result")).to_contain_text("demo is unavailable")


def test_text_from_sample_is_extracted_and_displayed_when_sample_is_clicked(page):
    fake_ocr(page, {"text": "Sign in"})
    page.goto("/demos/screenshot-reader/")

    page.get_by_alt_text("Sample login screen").click()

    expect(page.locator("#result")).to_have_text("Sign in")