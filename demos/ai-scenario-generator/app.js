const SCENARIOS_URL = "https://ektads246-github-io.onrender.com/scenarios";

const form = document.getElementById("requirement-form");
const requirement = document.getElementById("requirement");
const button = form.querySelector("button");
const status = document.getElementById("status");
const list = document.getElementById("scenarios");
const missed = document.getElementById("missed");

function addScenario(text) {
  const checkbox = document.createElement("input");
  checkbox.type = "checkbox";
  const label = document.createElement("label");
  label.append(checkbox, ` ${text} `);
  const item = document.createElement("li");
  item.append(label);
  list.append(item);
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  list.replaceChildren();
  missed.textContent = "";
  status.textContent = "Thinking… the first request can take a minute.";
  button.disabled = true;

  try {
    const response = await fetch(SCENARIOS_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text: requirement.value }),
    });
    const body = await response.json();
    if (response.ok) {
      body.scenarios.forEach(addScenario);
      status.textContent = "Tick the ones you'd have missed.";
    } else {
      status.textContent = typeof body.detail === "string"
        ? body.detail
        : "Please check your requirement.";
    }
  } catch {
    status.textContent = "The demo is unavailable. Please try again shortly.";
  } finally {
    button.disabled = false;
  }
});

list.addEventListener("change", () => {
  const ticked = list.querySelectorAll("input:checked").length;
  missed.textContent = `You'd have missed ${ticked} of ${list.children.length}.`;
});