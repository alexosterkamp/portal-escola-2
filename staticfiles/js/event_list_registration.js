(function() {
  function applyChoice(btn, input, item) {
    const value = item.getAttribute('data-value')
    const label = item.getAttribute('data-label')
    const btnClass = item.getAttribute('data-class') || 'btn-primary'

    input.value = value
    btn.textContent = label
    btn.className = 'btn dropdown-toggle ' + btnClass
  }

  const statusBtn   = document.getElementById('statusBtn')
  const statusInput = document.getElementById('statusInput')
  const statusDD = bootstrap.Dropdown.getOrCreateInstance(statusBtn)
  document.querySelectorAll('#statusMenu .dropdown-item').forEach(el => {
    el.addEventListener('click', function(ev) {
      ev.preventDefault()
      applyChoice(statusBtn, statusInput, this)
      statusDD.hide()
    })
  })

  const dateBtn   = document.getElementById('dateBtn')
  const dateInput = document.getElementById('dateInput')
  const dateDD    = bootstrap.Dropdown.getOrCreateInstance(dateBtn)
  document.querySelectorAll('#dateMenu .dropdown-item').forEach(el => {
    el.addEventListener('click', function(ev) {
      ev.preventDefault()
      applyChoice(dateBtn, dateInput, this)
      dateDD.hide()
    })
  })


  function initBtnFromValue(btn, input, menuSelector, fallbackLabel, fallbackClass) {
    const val = (input.value || '').toString()
    if (!val) {
      btn.textContent = fallbackLabel
      btn.className = 'btn dropdown-toggle ' + fallbackClass
      return
    }

    const current = document.querySelector(menuSelector + ' .dropdown-item[data-value="'+val+'"]')
    if (current) {
        applyChoice(btn, input, current)
    } else {
      btn.textContent = fallbackLabel
      btn.className = 'btn dropdown-toggle ' + fallbackClass
    }
  }

  initBtnFromValue(statusBtn, statusInput, '#statusMenu', 'SITUAÇÃO', 'btn-outline-dark')
  initBtnFromValue(dateBtn,    dateInput,    '#dateMenu',    'DIA',    'btn-outline-dark')

})()