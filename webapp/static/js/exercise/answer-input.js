document.addEventListener("DOMContentLoaded", () => {
    const inputAnswer = document.getElementById("input-answer");

    if (inputAnswer) {
        inputAnswer.focus();

        inputAnswer.addEventListener("keydown", (event) => {
            if (event.key === "Enter" && !event.isComposing) {
                event.preventDefault();
                document.getElementById("input-submit-button")?.click();
            }
        });
    }

    // Word-order exercise: Enter reveals or submits words when not typing or inside a modal
    document.addEventListener("keydown", (event) => {
        if (event.key !== "Enter" || event.isComposing) return;
        if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
        if (event.target?.closest("input, textarea, select, button, a, [contenteditable]")) return;
        if (document.querySelector(".guidance-overlay.is-open")) return;

        const popup = document.getElementById("popup-overlay");
        if (popup && popup.style.display !== "none") return;

        const showWordsBtn = document.getElementById("show-words-button");
        if (showWordsBtn && showWordsBtn.offsetParent !== null) {
            event.preventDefault();
            showWordsBtn.click();
            return;
        }

        const wordOrderSubmitBtn = document.getElementById("word-order-submit-button");
        if (wordOrderSubmitBtn && wordOrderSubmitBtn.offsetParent !== null) {
            event.preventDefault();
            wordOrderSubmitBtn.click();
        }
    });
});
