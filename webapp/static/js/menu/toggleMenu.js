function closeMainMenu() {
    const menu = document.getElementById("menu");
    const btn = document.querySelector(".hamburger");
    if (!menu || !menu.classList.contains("show")) return;

    menu.classList.remove("show");
    btn?.setAttribute("aria-expanded", "false");
}

function toggleMenu() {
    const menu = document.getElementById("menu");
    const btn = document.querySelector(".hamburger");
    if (!menu) return;

    const isOpen = menu.classList.toggle("show");
    btn?.setAttribute("aria-expanded", String(isOpen));

    if (isOpen && typeof closeLangMenu === "function") {
        closeLangMenu();
    }
}

document.addEventListener("click", (event) => {
    const menu = document.getElementById("menu");
    const btn = document.querySelector(".hamburger");
    if (!menu || !btn) return;

    if (!menu.contains(event.target) && !btn.contains(event.target)) {
        closeMainMenu();
    }
});

document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
        closeMainMenu();
    }
});
