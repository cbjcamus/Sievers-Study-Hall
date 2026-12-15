(() => {
    const toggle = document.getElementById("instruction-page-toggle");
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
            toggle.checked = Boolean(settings.instruction_page_enabled);
        })
        .catch(() => {
            toggle.checked = true;
        });

    toggle.addEventListener("change", async () => {
        const value = toggle.checked;

        try {
            await settingsApi.save({ instruction_page_enabled: value });
        } catch (err) {
            console.error("Failed to save instruction_page_enabled setting:", err);
            toggle.checked = !value;
        }
    });
})();
