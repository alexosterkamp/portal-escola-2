var regModal = document.getElementById('registerModal')

if (regModal) {
    regModal.addEventListener('show.bs.modal', function (event) {
        var button = event.relatedTarget
        var user = button.getAttribute('data-bs-user')
        var name = button.getAttribute('data-bs-name')
        var email = button.getAttribute('data-bs-email')
        var phone = button.getAttribute('data-bs-phone')
      
        var modalBody = regModal.querySelector('.modal-body')
        modalBody.querySelector('#name').value = name
        modalBody.querySelector('#email').value = email
        modalBody.querySelector('#phone').value = phone
      
        var form = regModal.querySelector('form')
        var currentAction = form.action
        form.action = currentAction.replace('register/0', 'register/' + user)
      })
}
