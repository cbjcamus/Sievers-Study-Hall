(function () {
    const banner = document.getElementById("resume-banner");
    const closeBtn = document.getElementById("resume-banner-close");
    if (!banner || !closeBtn) {
        return;
    }

    closeBtn.addEventListener("click", () => {
        const token = banner.dataset.resumeToken;
        if (token) {
            try {
                localStorage.setItem("dismissedResumeToken", token);
            } catch (e) {
                // Ignore storage failures in restricted browsing modes.
            }
        }
        banner.hidden = true;
    });
})();
