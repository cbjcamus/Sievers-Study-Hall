document.querySelectorAll(".exercise-row").forEach((row) => {
    row.addEventListener("click", (event) => {
        if (event.target.closest("a, button, form")) return;
        if (window.getSelection()?.toString()) return;

        const link = row.querySelector(".exercise-link");
        if (!link) return;

        if (event.ctrlKey || event.metaKey) {
            window.open(link.href, "_blank");
        } else {
            window.location.href = link.href;
        }
    });
});
