function toggleGenderHelp() {
    const tooltip = document.getElementById("gender-tooltip");
    if (!tooltip) return;

    tooltip.style.display = tooltip.style.display === "none" ? "block" : "none";
}

document.addEventListener("click", (event) => {
    const tooltip = document.getElementById("gender-tooltip");
    if (!tooltip || tooltip.style.display === "none") return;

    const container = tooltip.closest(".gender-help-container");
    if (container && !container.contains(event.target)) {
        tooltip.style.display = "none";
    }
});

document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;

    const tooltip = document.getElementById("gender-tooltip");
    if (tooltip && tooltip.style.display !== "none") {
        tooltip.style.display = "none";
    }
});
