document.querySelectorAll(".section-header").forEach((header) => {
    header.addEventListener("click", () => {
        const section = header.closest(".section");
        if (!section) return;

        const isCollapsed = section.classList.toggle("collapsed");
        const button = header.querySelector(".section-toggle");
        button?.setAttribute("aria-expanded", String(!isCollapsed));
    });
});
