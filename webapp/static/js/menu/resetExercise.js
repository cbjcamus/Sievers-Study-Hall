document.addEventListener("DOMContentLoaded", () => {
    const savedScrollPosition = sessionStorage.getItem("resetScrollPosition");

    if (savedScrollPosition !== null) {
        const top = Number(savedScrollPosition);
        if (Number.isFinite(top)) {
            window.scrollTo({ top, behavior: "instant" });
        }
        sessionStorage.removeItem("resetScrollPosition");
    }

    document.querySelectorAll(".refresh-form").forEach((form) => {
        form.addEventListener("submit", () => {
            sessionStorage.setItem("resetScrollPosition", String(window.scrollY));
        });
    });
});
