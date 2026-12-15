(() => {
    const toggleInput = document.getElementById("mode-toggle");
    if (!toggleInput) return;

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

    function applyTheme(theme) {
        const isDay = theme === "day";
        document.documentElement.classList.toggle("day-mode", isDay);
        document.body.classList.toggle("day-mode", isDay);
        try {
            localStorage.setItem("mode", theme);
        } catch {
            // Ignore storage errors in restricted browsing modes
        }
    }

    toggleInput.checked = document.body.classList.contains("day-mode");

    settingsApi.load()
        .then((settings) => {
            const theme = settings.theme === "day" ? "day" : "night";
            toggleInput.checked = theme === "day";
            applyTheme(theme);
        })
        .catch(() => {
            toggleInput.checked = false;
            applyTheme("night");
        });

    toggleInput.addEventListener("change", async () => {
        const theme = toggleInput.checked ? "day" : "night";
        const previousTheme = theme === "day" ? "night" : "day";

        applyTheme(theme);

        try {
            await settingsApi.save({ theme });
        } catch (err) {
            console.error("Failed to save theme setting:", err);
            toggleInput.checked = previousTheme === "day";
            applyTheme(previousTheme);
        }
    });
})();
