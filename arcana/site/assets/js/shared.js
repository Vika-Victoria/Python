const toggle = document.querySelector('.menu-toggle');
toggle?.addEventListener('click', () => {
  const open = toggle.closest('.header-inner').classList.toggle('open');
  toggle.setAttribute('aria-expanded', String(open));
});
