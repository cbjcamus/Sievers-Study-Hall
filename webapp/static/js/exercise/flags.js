function flagI18n(key, fallback) {
    if (window.FLAG_I18N && window.FLAG_I18N[key]) {
        return window.FLAG_I18N[key];
    }
    return fallback;
}

function toggleFlagForm(button) {
    const container = button?.closest(".flag-form-container");
    const form = container?.querySelector("form.flag-form");
    if (!form) return;

    form.classList.toggle("hidden");

    if (!form.classList.contains("hidden")) {
        form.querySelector("textarea")?.focus();
    }
}

function setFlagLoading(isLoading) {
    const overlay = document.getElementById("progress-loading-overlay");
    if (!overlay) return;

    const textEl = overlay.querySelector(".progress-loading-text");
    if (isLoading) {
        if (textEl) {
            if (!textEl.dataset.defaultText) {
                textEl.dataset.defaultText = textEl.textContent;
            }
            textEl.textContent = flagI18n("loading", "Flagging question…");
        }
        overlay.classList.add("visible");
    } else {
        overlay.classList.remove("visible");
        if (textEl && textEl.dataset.defaultText) {
            textEl.textContent = textEl.dataset.defaultText;
        }
    }
}

function ensureFlagModal() {
    let overlay = document.getElementById("flag-confirmation-overlay");
    if (overlay) return overlay;

    overlay = document.createElement("div");
    overlay.id = "flag-confirmation-overlay";
    overlay.className = "guidance-overlay";
    overlay.setAttribute("aria-hidden", "true");

    const modal = document.createElement("div");
    modal.className = "guidance-modal";
    modal.setAttribute("role", "dialog");
    modal.setAttribute("aria-modal", "true");
    modal.style.maxWidth = "420px";

    const header = document.createElement("div");
    header.className = "guidance-modal-header";

    const title = document.createElement("h2");
    title.id = "flag-confirmation-title";
    title.textContent = flagI18n("title", "Question flagged");

    const closeBtn = document.createElement("button");
    closeBtn.type = "button";
    closeBtn.className = "guidance-close";
    closeBtn.setAttribute("aria-label", flagI18n("close", "Close"));
    closeBtn.textContent = "×";
    closeBtn.addEventListener("click", closeFlagModal);

    header.appendChild(title);
    header.appendChild(closeBtn);

    const body = document.createElement("div");
    body.className = "guidance-modal-body";
    body.style.lineHeight = "1.4";

    const messageEl = document.createElement("p");
    messageEl.id = "flag-confirmation-message";
    body.appendChild(messageEl);

    modal.appendChild(header);
    modal.appendChild(body);
    overlay.appendChild(modal);
    document.body.appendChild(overlay);

    return overlay;
}

function openFlagModal(message, heading) {
    const overlay = ensureFlagModal();
    const titleEl = document.getElementById("flag-confirmation-title");
    if (titleEl) {
        titleEl.textContent = heading || flagI18n("title", "Question flagged");
    }
    const messageEl = document.getElementById("flag-confirmation-message");
    if (messageEl && message) {
        messageEl.replaceChildren();
        const parts = message.split(/<br\s*\/?>/i);
        parts.forEach(function (part, idx) {
            if (idx > 0) {
                messageEl.appendChild(document.createElement("br"));
            }
            messageEl.appendChild(document.createTextNode(part));
        });
    }
    overlay.classList.add("is-open");
    overlay.setAttribute("aria-hidden", "false");
}

function closeFlagModal() {
    const overlay = document.getElementById("flag-confirmation-overlay");
    if (!overlay) return;
    overlay.classList.remove("is-open");
    overlay.setAttribute("aria-hidden", "true");
}

document.addEventListener("click", function (e) {
    const overlay = document.getElementById("flag-confirmation-overlay");
    if (!overlay || !overlay.classList.contains("is-open")) return;
    if (e.target === overlay) closeFlagModal();
});

document.addEventListener("keydown", function (e) {
    const overlay = document.getElementById("flag-confirmation-overlay");
    if (!overlay || !overlay.classList.contains("is-open")) return;
    if (e.key === "Escape") closeFlagModal();
});

document.addEventListener("DOMContentLoaded", function () {
    const forms = document.querySelectorAll("form.flag-form");
    if (!forms.length) return;

    forms.forEach(function (form) {
        form.addEventListener("submit", async function (event) {
            event.preventDefault();

            const submitButton = form.querySelector('button[type="submit"]');
            if (submitButton) submitButton.disabled = true;
            setFlagLoading(true);

            try {
                const response = await fetch(form.action, {
                    method: "POST",
                    body: new FormData(form),
                    headers: { "X-Requested-With": "XMLHttpRequest" }
                });

                if (!response.ok) {
                    openFlagModal(
                        flagI18n("errorMessage", "Could not flag this answer right now.<br><br>Please try again."),
                        flagI18n("errorTitle", "Error")
                    );
                    return;
                }

                const data = await response.json();
                if (data && data.flagged) {
                    form.reset();
                    form.classList.add("hidden");
                    openFlagModal(
                        data.message || flagI18n("defaultMessage", "This answer has been flagged for review.<br><br>Thank you!")
                    );
                }
            } catch (err) {
                console.error("Flag error:", err);
                openFlagModal(
                    flagI18n("errorMessage", "Could not flag this answer right now.<br><br>Please try again."),
                    flagI18n("errorTitle", "Error")
                );
            } finally {
                setFlagLoading(false);
                if (submitButton) submitButton.disabled = false;
            }
        });
    });
});
