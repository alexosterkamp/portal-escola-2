document.addEventListener("DOMContentLoaded", function () {
    const configEl = document.getElementById("profile-config")
    const config = JSON.parse(configEl.textContent)

    if (config && config.show_password_modal) {
        const modalEl = document.getElementById('passwordModal')

        if (modalEl) {
            const passwordModal = new bootstrap.Modal(modalEl)
            passwordModal.show()
        }
    }
})
