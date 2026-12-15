document.addEventListener("DOMContentLoaded", () => {
    const forms = document.querySelectorAll(".bookmark-form");
    if (!forms.length) return;

    forms.forEach((form) => {
        form.addEventListener("submit", async (event) => {
            event.preventDefault();

            const submitButton = form.querySelector('button[type="submit"]');
            if (submitButton?.disabled) return;
            if (submitButton) submitButton.disabled = true;

            const icon = form.querySelector(".bookmark-icon");
            const full = form.dataset.iconFull;
            const empty = form.dataset.iconEmpty;

            try {
                const response = await fetch(form.action, {
                    method: "POST",
                    body: new FormData(form),
                    headers: { "X-Requested-With": "XMLHttpRequest" }
                });

                if (!response.ok) return;

                const data = await response.json();
                if (icon && full && empty && "bookmarked" in data) {
                    icon.src = data.bookmarked ? full : empty;
                }
            } catch (err) {
                console.error("Bookmark error:", err);
            } finally {
                if (submitButton) submitButton.disabled = false;
            }
        });
    });
});
