document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('cart-form');
  const sizeInput = document.getElementById('size-input'); // null when product has no sizes
  const sizePicker = document.getElementById('size-picker');
  const sizeError = document.getElementById('size-error');
  const sizeToast = document.getElementById('size-toast');
  const needsSize = Boolean(sizeInput);
  let toastTimer = null;

  function hideSizeError() {
    if (sizePicker) sizePicker.classList.remove('has-error');
    if (sizeError) sizeError.hidden = true;
    if (sizeToast) {
      sizeToast.classList.remove('is-visible');
      sizeToast.hidden = true;
    }
    if (toastTimer) {
      clearTimeout(toastTimer);
      toastTimer = null;
    }
  }

  function showSizeError() {
    if (sizePicker) {
      sizePicker.classList.remove('has-error');
      void sizePicker.offsetWidth; // restart shake animation if clicked repeatedly
      sizePicker.classList.add('has-error');
    }
    if (sizeError) sizeError.hidden = false;
    if (sizeToast) {
      sizeToast.hidden = false;
      requestAnimationFrame(() => sizeToast.classList.add('is-visible'));
      if (toastTimer) clearTimeout(toastTimer);
      toastTimer = setTimeout(() => {
        sizeToast.classList.remove('is-visible');
        setTimeout(() => {
          if (!sizeToast.classList.contains('is-visible')) sizeToast.hidden = true;
        }, 200);
      }, 3200);
    }
  }

  function selectSize(size) {
    sizeInput.value = size;
    document.querySelectorAll('.size-btn').forEach((btn) => {
      btn.classList.toggle('selected', btn.dataset.size === size);
    });
    hideSizeError();
  }

  document.addEventListener('click', (e) => {
    const sizeBtn = e.target.closest('.size-btn');
    if (sizeBtn && needsSize) {
      selectSize(sizeBtn.dataset.size);
      return;
    }

    if (e.target.closest('#add-btn')) {
      if (needsSize && !sizeInput.value) {
        showSizeError();
      } else {
        form.requestSubmit();
      }
    }
  });
});
