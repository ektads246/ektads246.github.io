const OCR_URL = "https://ektads246-github-io.onrender.com/ocr";

const dropZone = document.getElementById("drop-zone");
const fileInput = document.getElementById("file-input");
const result = document.getElementById("result");
const samples = [...document.querySelectorAll(".samples img")];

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

async function readSample(url) {
  const response = await fetch(url);
  readScreenshot(await response.blob());
}

samples.forEach((sample) => {
  sample.addEventListener("click", () => readSample(sample.src));
  sample.addEventListener("keydown", (event) => {
    if (event.key === "Enter") readSample(sample.src);
  });
  sample.addEventListener("dragstart", (event) => {
    event.dataTransfer.setData("text/plain", sample.src);
  });
});

fileInput.addEventListener("change", () => readScreenshot(fileInput.files[0]));
dropZone.addEventListener("dragover", (event) => event.preventDefault());
dropZone.addEventListener("drop", (event) => {
  event.preventDefault();
  const draggedUrl = event.dataTransfer.getData("text/plain");
  const isSample = samples.some((sample) => sample.src === draggedUrl);
  if (isSample) readSample(draggedUrl);
  else readScreenshot(event.dataTransfer.files[0]);
});