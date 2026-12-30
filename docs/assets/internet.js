(() => {
  const toast = document.querySelector('#global-status');
  let toastTimer;
  function notice(message, card) {
    if (card) card.querySelector('.copy-status').textContent = message;
    toast.textContent = message;
    toast.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { toast.hidden = true; }, 3500);
  }
  function legacyCopy(value) {
    const field = document.createElement('textarea');
    field.value = value;
    field.setAttribute('readonly', '');
    Object.assign(field.style, { position: 'fixed', left: '-9999px', top: '0' });
    document.body.append(field);
    const previous = document.activeElement;
    field.select();
    let ok = false;
    try { ok = document.execCommand('copy'); } catch (_) { /* manual fallback below */ }
    field.remove();
    previous?.focus();
    return ok;
  }
  async function copy(value, card, open = false) {
    let ok = false;
    try {
      if (navigator.clipboard?.writeText) {
        await navigator.clipboard.writeText(value);
        ok = true;
      } else {
        ok = legacyCopy(value);
      }
    } catch (_) {
      ok = legacyCopy(value);
    }
    if (ok) {
      notice(open ? 'Промпт скопирован. Вставь его в открывшийся чат.' : 'Скопировано в буфер обмена.', card);
    } else {
      notice('Копирование запрещено браузером. Выдели текст и скопируй вручную.', card);
      if (card) { const field = card.querySelector('textarea'); field.focus(); field.select(); }
    }
  }
  document.querySelectorAll('[data-copy]').forEach(button => {
    button.addEventListener('click', () => {
      const card = button.closest('.prompt-card');
      const value = card ? card.querySelector('textarea').value : button.closest('.command').querySelector('code').textContent;
      copy(value, card);
    });
  });
  document.querySelectorAll('[data-open]').forEach(link => {
    link.addEventListener('click', () => {
      const card = link.closest('.prompt-card');
      // Keep native target=_blank navigation in the user gesture. Never send text via URL.
      copy(card.querySelector('textarea').value, card, true);
    });
  });
  document.querySelectorAll('[data-reset]').forEach(button => {
    button.addEventListener('click', () => {
      const card = button.closest('.prompt-card');
      const field = card.querySelector('textarea');
      field.value = field.defaultValue;
      notice('Исходный промпт восстановлен.', card);
    });
  });
  const cards = [...document.querySelectorAll('.prompt-card')];
  const filters = [...document.querySelectorAll('[data-filter]')];
  filters.forEach(button => button.addEventListener('click', () => {
    filters.forEach(other => other.setAttribute('aria-pressed', String(other === button)));
    cards.forEach(card => { card.hidden = button.dataset.filter !== 'Все' && card.dataset.group !== button.dataset.filter; });
    document.querySelector('#prompt-count').textContent = 'Показано: ' + cards.filter(card => !card.hidden).length + ' из ' + cards.length;
  }));
  document.querySelector('#print-guide').addEventListener('click', () => window.print());
})();
