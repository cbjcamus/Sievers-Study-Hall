function closeLangMenu() {
    const menu = document.getElementById("lang-menu");
    const btn = document.querySelector(".lang-button");
    if (!menu || !menu.classList.contains("show")) return;

    menu.classList.remove("show");
    btn?.setAttribute("aria-expanded", "false");
}

function toggleLangMenu() {
    const menu = document.getElementById("lang-menu");
    const btn = document.querySelector(".lang-button");
    if (!menu) return;

    const isOpen = menu.classList.toggle("show");
    btn?.setAttribute("aria-expanded", String(isOpen));

    if (isOpen && typeof closeMainMenu === "function") {
        closeMainMenu();
    }
}

document.addEventListener("click", (event) => {
    const menu = document.getElementById("lang-menu");
    const btn = document.querySelector(".lang-button");
    if (!menu || !btn) return;

    if (!menu.contains(event.target) && !btn.contains(event.target)) {
        closeLangMenu();
    }
});

document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
        closeLangMenu();
    }
});
