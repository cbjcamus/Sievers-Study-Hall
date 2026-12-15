(() => {
    const toggle = document.getElementById("hide-options-word-order-toggle");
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

    toggle.checked = false;

    settingsApi.load()
        .then((settings) => {
            toggle.checked = Boolean(settings.hide_options_word_order);
        })
        .catch(() => {
            toggle.checked = false;
        });

    toggle.addEventListener("change", async () => {
        const value = toggle.checked;

        try {
            await settingsApi.save({ hide_options_word_order: value });
        } catch (err) {
            console.error("Failed to save hide_options_word_order setting:", err);
            toggle.checked = !value;
        }
    });
})();
