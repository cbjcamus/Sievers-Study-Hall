(() => {
    const toggle = document.getElementById("intermediate-feedback-page-toggle");
    if (!toggle) return;

    const settingsApi = (window.__sieversSettings ||= {
        load() {
            if (!this._promise) {
                this._promise = fetch("/api/settings").then((response) => {
                    if (!response.ok) throw new Error(`HTTP ${response.status}`);
                    return response.json();
                });
            }
            return this._promise;
        },
        async save(payload) {
            const response = await fetch("/api/settings", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });
            if (!response.ok) throw new Error(`HTTP ${response.status}`);
            return response.json();
        }
    });

    toggle.checked = true;

    settingsApi.load()
        .then((settings) => {
            toggle.checked = Boolean(settings.feedback_enabled);
        })
        .catch(() => {
            toggle.checked = true;
        });

    toggle.addEventListener("change", async () => {
        const value = toggle.checked;

        try {
            await settingsApi.save({ feedback_enabled: value });
        } catch (err) {
            console.error("Failed to save feedback_enabled setting:", err);
            toggle.checked = !value;
        }
    });
})();
