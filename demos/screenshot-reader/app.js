const OCR_URL = "https://ektads246-github-io.onrender.com/ocr";

const dropZone = document.getElementById("drop-zone");
const fileInput = document.getElementById("file-input");
const result = document.getElementById("result");

async function readScreenshot(file) {
  if (!file) return;
  result.textContent = "Reading… the first request can take a minute.";
  const upload = new FormData();
  upload.append("file", file);

  try {
    const response = await fetch(OCR_URL, { method: "POST", body: upload });
    const body = await response.json();
    result.textContent = response.ok
      ? body.text || "No text found."
      : body.detail;
  } catch {
    result.textContent = "The demo is unavailable. Please try again shortly.";
  }
}

fileInput.addEventListener("change", () => readScreenshot(fileInput.files[0]));
dropZone.addEventListener("dragover", (event) => event.preventDefault());
dropZone.addEventListener("drop", (event) => {
  event.preventDefault();
  readScreenshot(event.dataTransfer.files[0]);
});