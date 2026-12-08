const menuToggle = document.querySelector(".menu-toggle");
const navigation = document.querySelector("#main-nav");
const brand = document.querySelector(".brand");
const mobileLayout = window.matchMedia("(max-width: 800px)");

function closeMenu({ restoreFocus = false } = {}) {
  menuToggle.setAttribute("aria-expanded", "false");
  if (restoreFocus) {
    menuToggle.focus({ preventScroll: true });
  }
}

menuToggle.addEventListener("click", () => {
  const isOpen = menuToggle.getAttribute("aria-expanded") === "true";
  menuToggle.setAttribute("aria-expanded", String(!isOpen));
});

navigation.addEventListener("click", (event) => {
  if (mobileLayout.matches && event.target.closest("a")) {
    closeMenu({ restoreFocus: true });
  }
});

brand.addEventListener("click", () => closeMenu());
mobileLayout.addEventListener("change", () => closeMenu());

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && menuToggle.getAttribute("aria-expanded") === "true") {
    closeMenu({ restoreFocus: true });
  }
});

menuToggle.hidden = false;
