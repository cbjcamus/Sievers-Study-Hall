(() => {
    const BOOLEAN_TOGGLES = [
        { id: "intermediate-feedback-page-toggle", key: "feedback_enabled", defaultValue: true },
        { id: "special-character-toggle", key: "special_characters_enabled", defaultValue: true },
        { id: "instruction-page-toggle", key: "instruction_page_enabled", defaultValue: true },
        { id: "hide-options-word-order-toggle", key: "hide_options_word_order", defaultValue: false },
        { id: "mix-isolation-exercises-toggle", key: "mix_isolation_exercises", defaultValue: false },
        { id: "mix-short-writing-exercises-toggle", key: "mix_short_writing_exercises", defaultValue: false },
    ];

    const settingsApi = {
        async load() {
            const response = await fetch("/api/settings");
            if (!response.ok) throw new Error(`HTTP ${response.status}`);
            return response.json();
        },
        async save(payload) {
            const response = await fetch("/api/settings", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload),
            });
            if (!response.ok) throw new Error(`HTTP ${response.status}`);
            return response.json();
        },
    };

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

    const modeToggle = document.getElementById("mode-toggle");
    if (modeToggle) {
        modeToggle.checked = document.body.classList.contains("day-mode");
        modeToggle.addEventListener("change", async () => {
            const theme = modeToggle.checked ? "day" : "night";
            const previousTheme = theme === "day" ? "night" : "day";

            applyTheme(theme);

            try {
                await settingsApi.save({ theme });
            } catch (err) {
                console.error("Failed to save theme setting:", err);
                modeToggle.checked = previousTheme === "day";
                applyTheme(previousTheme);
            }
        });
    }

    const boundToggles = [];
    for (const cfg of BOOLEAN_TOGGLES) {
        const input = document.getElementById(cfg.id);
        if (!input) continue;

        input.checked = cfg.defaultValue;
        input.addEventListener("change", async () => {
            const value = input.checked;
            try {
                await settingsApi.save({ [cfg.key]: value });
            } catch (err) {
                console.error(`Failed to save ${cfg.key} setting:`, err);
                input.checked = !value;
            }
        });
        boundToggles.push({ input, ...cfg });
    }

    if (!modeToggle && boundToggles.length === 0) return;

    settingsApi
        .load()
        .then((settings) => {
            if (modeToggle) {
                const theme = settings.theme === "day" ? "day" : "night";
                modeToggle.checked = theme === "day";
                applyTheme(theme);
            }
            for (const { input, key } of boundToggles) {
                input.checked = Boolean(settings[key]);
            }
        })
        .catch(() => {
            if (modeToggle) {
                modeToggle.checked = false;
                applyTheme("night");
            }
            for (const { input, defaultValue } of boundToggles) {
                input.checked = defaultValue;
            }
        });
})();
