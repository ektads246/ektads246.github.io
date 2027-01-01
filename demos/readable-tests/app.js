const REPO_URL = "https://github.com/ektads246/ektads246.github.io";
const RESULTS_URL = "https://raw.githubusercontent.com/ektads246/ektads246.github.io/test-results/results.json";

const buildSummary = document.getElementById("build");

async function fetchResults() {
  const response = await fetch(RESULTS_URL, { cache: "no-store" });
  if (!response.ok) throw new Error("Results not available");
  return response.json();
}

function readableName(testName) {
  const words = testName
    .replace(/^test_/, "")
    .replace("[chromium]", "")
    .replace("[chromium-", " [")
    .replaceAll("_", " ");
  return words[0].toUpperCase() + words.slice(1);
}

function showBuild(results) {
  const date = new Date(results.finished).toLocaleString();
  const runLink = document.createElement("a");
  runLink.href = `${REPO_URL}/actions/runs/${results.run}`;
  runLink.textContent = "View run";
  buildSummary.replaceChildren(
    `Build of ${date}, commit ${results.commit.slice(0, 7)}. `, runLink);
}

function showOutcome(status, test) {
  status.textContent = test ? `${test.outcome} (${test.seconds} s)` : "not found";
  status.dataset.outcome = test ? test.outcome : "";
}

function testRow(test, commit) {
  const sourceLink = document.createElement("a");
  sourceLink.href = `${REPO_URL}/blob/${commit}/${test.file}`;
  sourceLink.textContent = readableName(test.name);

  const status = document.createElement("span");
  status.textContent = "not loaded";

  const button = document.createElement("button");
  button.type = "button";
  button.className = "action";
  button.textContent = "Show result";
  button.addEventListener("click", () => loadResults([{ name: test.name, status }]));

  const row = document.createElement("li");
  row.dataset.name = test.name;
  row.append(sourceLink, status, button);
  return row;
}

async function loadResults(rows) {
  try {
    const results = await fetchResults();
    showBuild(results);
    rows.forEach(({ name, status }) =>
      showOutcome(status, results.tests.find((test) => test.name === name)));
  } catch {
    buildSummary.textContent = "Results are unavailable. Please try again shortly.";
  }
}

async function listTests() {
  try {
    const results = await fetchResults();
    results.tests.forEach((test) => {
      const group = test.file.startsWith("tests/api/") ? "api-tests" : "ui-tests";
      document.getElementById(group).append(testRow(test, results.commit));
    });
    showBuild(results);
  } catch {
    buildSummary.textContent = "Results are unavailable. Please try again shortly.";
  }
}

document.getElementById("load-all").addEventListener("click", () => {
  const rows = [...document.querySelectorAll(".test-list li")].map((row) => ({
    name: row.dataset.name,
    status: row.querySelector("span"),
  }));
  loadResults(rows);
});

listTests();