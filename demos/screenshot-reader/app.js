const OCR_URL = "https://ektads246-github-io.onrender.com/ocr";

const dropZone = document.getElementById("drop-zone");
const fileInput = document.getElementById("file-input");
const result = document.getElementById("result");

async function readSample(url) {
  const response = await fetch(url);
  readScreenshot(await response.blob());
}

const samples = [...document.querySelectorAll(".samples img")];

samples.forEach((sample) => {
  sample.addEventListener("click", () => readSample(sample.src));
  sample.addEventListener("keydown", (event) => {
    if (event.key === "Enter") readSample(sample.src);
  });
  sample.addEventListener("dragstart", (event) => {
    event.dataTransfer.setData("text/plain", sample.src);
  });
});

dropZone.addEventListener("drop", (event) => {
  event.preventDefault();
  const draggedUrl = event.dataTransfer.getData("text/plain");
  const isSample = samples.some((sample) => sample.src === draggedUrl);
  if (isSample) readSample(draggedUrl);
  else readScreenshot(event.dataTransfer.files[0]);
});