const successSound = new Audio('/static/sound/success.mp3')
const historyList = document.getElementById("scan-history")
const scannedCodes = new Set()
const scanHistory = []


let currentFacingMode = "user"
let html5QrCode
let isScanning = false


document.addEventListener("DOMContentLoaded", function () {
    startScanner()
})


document.getElementById("toggleCamera").addEventListener("click", () => {
    currentFacingMode = currentFacingMode === "user" ? "environment" : "user"

    startScanner()
})


async function startScanner() {
    if (isScanning) {
        await html5QrCode.stop()
        isScanning = false
    }

    html5QrCode = new Html5Qrcode("reader")
    const config = { fps: 10, qrbox: 250 }

    try { 
        await html5QrCode.start({ facingMode: currentFacingMode }, config, onScanSuccess)
        isScanning = true
    } catch (err) {
        console.error("Erro ao iniciar a câmera:", err)
    }
}


function onScanSuccess(decodedText) {
    if (scannedCodes.has(decodedText)) return

    scannedCodes.add(decodedText)

    setTimeout(() => scannedCodes.delete(decodedText), 2000);

    const pathParts = window.location.pathname.split('/');
    const event_id  = pathParts[2];

    fetch(`/confirm_presence/${event_id}`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": getCSRFToken()
        },
        body: JSON.stringify({ code: decodedText })
        })
        .then(response => {
            console.log(response)
            
        if (response.status === 403) {
            throw new Error("Sua sessão expirou. Recarregue a página para continuar.")
        }
        
        return response.json()
        })
        .then(data => {
        if (data.status === "ok") {
            // updateHistory(`✅ ${data.name} — ${data.event}`, true)
            updateHistory(`✅ ${data.name.toUpperCase()}`, true)
            successSound.play()
        } else if (data.status === "dif_event") {
            updateHistory(`❌ CÓDIGO VÁLIDO SOMENTE PARA O EVENTO ${data.event}`, false)
        } else if (data.status === "not_started") {
            updateHistory("❌ EVENTO AINDA NÃO INICIOU", false)
        } else if (data.status === "finished") {
            updateHistory("❌ EVENTO JÁ TERMINOU", false)
        } else {
            updateHistory("❌ CÓDIGO INVÁLIDO OU INSCRIÇÃO NÃO ENCONTRADA", false)
        }
        })
        .catch(error => {
        updateHistory("⚠️ " + error.message, false)
        })
}


function updateHistory(message, success = true) {
    const item = document.createElement("li");

    item.className = "list-group-item d-flex justify-content-between align-items-center"
    item.classList.add(success ? "list-group-item-success" : "list-group-item-danger")
    item.innerText = message

    scanHistory.unshift(item)
    if (scanHistory.length > 5) scanHistory.pop()

    historyList.innerHTML = ''
    scanHistory.forEach(el => historyList.appendChild(el))
}
