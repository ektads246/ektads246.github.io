const SCENARIOS_URL = "https://ektads246-github-io.onrender.com/scenarios";
const MAX_MAILTO_LENGTH = 1900;

const form = document.getElementById("requirement-form");
const requirement = document.getElementById("requirement");
const generateButton = form.querySelector("button");
const status = document.getElementById("status");
const scenarioList = document.getElementById("scenarios");
const missedCountMessage = document.getElementById("missed");
const suggest = document.getElementById("suggest");
const draftPanel = document.getElementById("draft-panel");
const draftText = document.getElementById("draft-text");
const copyButton = document.getElementById("copy-draft");
const copyStatus = document.getElementById("copy-status");
const emptyLink = suggest.href;

function addScenario(text) {
  const checkbox = document.createElement("input");
  checkbox.type = "checkbox";
  const label = document.createElement("label");
  label.append(checkbox, ` ${text} `);
  const item = document.createElement("li");
  item.append(label);
  scenarioList.append(item);
}

function mailtoWithBody(body) {
  return `${emptyLink}&body=${encodeURIComponent(body)}`;
}

function prepareDraft(text, scenarios) {
  const draft = `Requirement:\n${text}\n\nGenerated scenarios:\n- ${scenarios.join("\n- ")}\n\nMy Suggestions:\n- `;
  draftText.value = draft;
  const fullLink = mailtoWithBody(draft);
  suggest.href = fullLink.length < MAX_MAILTO_LENGTH 
    ? fullLink 
    : mailtoWithBody("Please paste the message copied from the page here.");
}

function clearResults() {
  scenarioList.replaceChildren();
  missedCountMessage.textContent = "";
  draftText.value = "";
  draftPanel.hidden = true;
  copyStatus.textContent = "";
  suggest.href = emptyLink;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  clearResults();
  status.textContent = "Thinking… the first request can take a minute.";
  generateButton.disabled = true;
  const text = requirement.value.trim();

  try {
    const response = await fetch(SCENARIOS_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });
    const body = await response.json();
    if (response.ok) {
      body.scenarios.forEach(addScenario);
      prepareDraft(text, body.scenarios);
      status.textContent = "Tick the ones you'd have missed.";
    } else {
      status.textContent = typeof body.detail === "string"
        ? body.detail
        : "Please check your requirement.";
    }
  } catch {
    status.textContent = "The demo is unavailable. Please try again shortly.";
  } finally {
    generateButton.disabled = false;
  }
});

scenarioList.addEventListener("change", () => {
  const ticked = scenarioList.querySelectorAll("input:checked").length;
  missedCountMessage.textContent = `You'd have missed ${ticked} of ${scenarioList.children.length}.`;
});

suggest.addEventListener("click", () => {
  if (draftText.value) draftPanel.hidden = false;
});

copyButton.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(draftText.value);
    copyStatus.textContent = "Copied!";
  } catch {
    draftText.select();
    copyStatus.textContent = "Copy failed.";
  }
});
