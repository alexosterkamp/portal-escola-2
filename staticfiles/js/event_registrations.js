function closeQrModal() {
    window.location.href = window.location.pathname
}


document.addEventListener("DOMContentLoaded", function () {
    const configEl = document.getElementById("registrations-config")
    const config = JSON.parse(configEl.textContent)

    if (config && config.show_qr_modal > 0) { // show_qr_modal is integer!
        const modalEl = document.getElementById('qrModal' + config.show_qr_modal)

        if (modalEl) {
            const qrCodeModal = new bootstrap.Modal(modalEl)
            qrCodeModal.show()
        }
    }

});