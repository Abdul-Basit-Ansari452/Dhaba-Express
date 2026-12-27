document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") {
    const menu = document.querySelector(".mobile-nav[open]");
    if (menu) {
      menu.open = false;
      menu.querySelector("summary")?.focus();
    }
  }
});

document.querySelectorAll("form[data-pending-label]").forEach((form) => {
  form.addEventListener("submit", () => {
    const button = form.querySelector('button[type="submit"]');
    if (button && form.checkValidity()) {
      button.textContent = form.dataset.pendingLabel;
      button.disabled = true;
    }
  });
});
