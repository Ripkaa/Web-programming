const menuToggle = document.querySelector(".menu-toggle");
const navigation = document.querySelector("#main-navigation");
const brand = document.querySelector(".brand");
const canUseMobileMenu = window.matchMedia("(max-width: 700px)");

function closeMenu() {
  menuToggle.setAttribute("aria-expanded", "false");
}

menuToggle.addEventListener("click", () => {
  const isOpen = menuToggle.getAttribute("aria-expanded") === "true";
  menuToggle.setAttribute("aria-expanded", String(!isOpen));
});

brand.addEventListener("click", closeMenu);

navigation.addEventListener("click", (event) => {
  if (canUseMobileMenu.matches && event.target.closest("a")) {
    closeMenu();
    menuToggle.focus({ preventScroll: true });
  }
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && menuToggle.getAttribute("aria-expanded") === "true") {
    closeMenu();
    menuToggle.focus({ preventScroll: true });
  }
});

canUseMobileMenu.addEventListener("change", closeMenu);
