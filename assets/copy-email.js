document.querySelectorAll('a[href^="mailto:"]').forEach((link) => {
  const address = link.getAttribute("href").replace("mailto:", "");
  const status = document.createElement("span");
  status.setAttribute("role", "status");
  link.after(status);

  link.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(address);
      status.textContent = " Email copied";
    } catch {
      status.textContent = ` ${address}`;
    }
    setTimeout(() => (status.textContent = ""), 4000);
  });
});