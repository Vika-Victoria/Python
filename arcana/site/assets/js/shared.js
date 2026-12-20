const toggle = document.querySelector('.menu-toggle');
toggle?.addEventListener('click', () => {
  const open = toggle.closest('.header-inner').classList.toggle('open');
  toggle.setAttribute('aria-expanded', String(open));
});
document.querySelectorAll('[data-show-password]').forEach(control => {
  control.addEventListener('change', () => {
    control.closest('form').querySelectorAll('input[autocomplete$="password"]').forEach(input => {
      input.type = control.checked ? 'text' : 'password';
    });
  });
});
document.querySelectorAll('form[data-demo]').forEach(form => {
  const confirm = form.querySelector('#confirm');
  const password = form.querySelector('#password');
  const validate = () => confirm?.setCustomValidity(confirm.value !== password.value ? 'Паролі мають збігатися.' : '');
  confirm?.addEventListener('input', validate);
  password?.addEventListener('input', validate);
  form.addEventListener('submit', event => {
    event.preventDefault();
    const status = form.querySelector('[role="status"]');
    status.textContent = form.dataset.demo;
    status.hidden = false;
  });
});
