for (const form of document.querySelectorAll("[data-demo-form]")) {
  const result = form.querySelector('[role="status"]');

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    result.hidden = false;
  });

  form.addEventListener("input", () => {
    result.hidden = true;
  });
}
