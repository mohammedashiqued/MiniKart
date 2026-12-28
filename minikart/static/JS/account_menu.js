document.addEventListener('DOMContentLoaded', () => {
  const menu = document.querySelector('.account-menu');
  if (!menu) return;

  const toggle = menu.querySelector('.account-toggle');
  if (!toggle) return;

  const setOpen = (isOpen) => {
    menu.classList.toggle('open', isOpen);
    toggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
  };

  toggle.addEventListener('click', (e) => {
    e.preventDefault();
    setOpen(!menu.classList.contains('open'));
  });

  document.addEventListener('click', (e) => {
    if (!menu.contains(e.target)) setOpen(false);
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') setOpen(false);
  });
});
