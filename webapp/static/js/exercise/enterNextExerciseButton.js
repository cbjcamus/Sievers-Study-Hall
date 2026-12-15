document.addEventListener("keydown", (event) => {
    if (event.key !== "Enter" || event.isComposing) return;
    if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
    if (event.target?.closest("input, textarea, select, button, a, [contenteditable]")) return;
    if (document.querySelector(".guidance-overlay.is-open")) return;

    const popup = document.getElementById("popup-overlay");
    if (popup && popup.style.display !== "none") return;

    const nextBtn = document.querySelector(".next-exercise-button");
    if (nextBtn) {
        event.preventDefault();
        nextBtn.click();
    }
});
