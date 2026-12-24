document.addEventListener('DOMContentLoaded', () => {
  const modal = document.getElementById('size-modal');     // null when product has no sizes
  const form = document.getElementById('cart-form');
  const sizeInput = document.getElementById('size-input'); // null when product has no sizes
  const needsSize = Boolean(sizeInput);

  function selectSize(size) {
    sizeInput.value = size;
    document.querySelectorAll('.size-btn').forEach(b => {
      b.classList.toggle('selected', b.dataset.size === size);
    });
  }

  document.addEventListener('click', (e) => {
    const sizeBtn = e.target.closest('.size-btn');

    if (sizeBtn && needsSize) {
      selectSize(sizeBtn.dataset.size);
      if (sizeBtn.closest('#size-modal')) {   // pick inside popup: close and add
        modal.hidden = true;
        form.requestSubmit();
      }
      return;
    }

    if (e.target.closest('#add-btn')) {
      if (needsSize && !sizeInput.value) {
        modal.hidden = false;                 // sized product, no size yet: popup
      } else {
        form.requestSubmit();                 // watch, or size already picked
      }
      return;
    }

    if (modal && e.target.closest('#modal-close')) {
      modal.hidden = true;
    }
  });
});