document.getElementById('citySelect').addEventListener('change', function () {
    const city = this.value.toLowerCase()
    const url = baseUrlTo.replace('/florianopolis', `/${encodeURIComponent(city)}`)
  
    window.location.href = url;
  })