/* lp4: popup form, floater */
(function () {
  var doc = document.documentElement;
  var modal = document.getElementById('modal'), box = document.getElementById('formbox'), home = document.getElementById('formhome');
  var slot = modal && modal.querySelector('.mslot'), last = null;
  function open(from) {
    if (!modal || !box) return;
    last = from || null; slot.appendChild(box); modal.hidden = false; doc.classList.add('modal-open');
    document.body.style.overflow = 'hidden';
    var f = box.querySelector('input:not([type=hidden])'); if (f) setTimeout(function () { f.focus(); }, 60);
    window.dataLayer = window.dataLayer || []; window.dataLayer.push({ event: 'lead_form_open', source: (from && (from.id || from.textContent || '').trim().slice(0, 60)) || '' });
  }
  function close() {
    if (!modal || modal.hidden) return;
    home.appendChild(box); modal.hidden = true; doc.classList.remove('modal-open'); document.body.style.overflow = '';
    if (last && last.focus) last.focus();
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('[data-open-form]');
    if (t) { e.preventDefault(); e.stopPropagation(); open(t); return; }
    if (modal && !modal.hidden && (e.target === modal || (e.target.closest && e.target.closest('.mx')))) close();
  }, true);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  var fl = document.getElementById('floater');
  if (fl) {
    var onScroll = function () { fl.classList.toggle('is-visible', (window.scrollY || 0) > 140); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }
})();
