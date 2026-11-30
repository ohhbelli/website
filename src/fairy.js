/* BELLI · Fairy-Look */

/* Fairy-Fam Anmeldung
   Sobald das Brevo-Formular existiert, dessen Adresse
   (https://…sibforms.com/serve/…) in data-action am <form id="fairy-form"> eintragen.
   Solange data-action leer ist, öffnet der Button eine Anmelde-Mail. */
(() => {
  const form = document.getElementById('fairy-form');
  if (!form) return;
  const state = form.querySelector('.fairy__state');
  const mail = form.querySelector('input[type=email]');
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (form.querySelector('.hp').value) return;
    if (!mail.checkValidity()) { state.textContent = 'Hm, die Adresse sieht noch nicht ganz richtig aus.'; mail.focus(); return; }
    const action = form.dataset.action;
    if (!action) {
      location.href = 'mailto:info@bellimusik.de?subject=Fairy-Fam&body=' +
        encodeURIComponent('Ich möchte Teil der Fairy-Fam werden ✨\n' + mail.value);
      return;
    }
    state.textContent = 'Der Feenstaub fliegt …';
    try {
      const data = new FormData();
      data.append('EMAIL', mail.value);
      data.append('email_address_check', '');
      data.append('locale', 'de');
      data.append('html_type', 'simple');
      await fetch(action, { method: 'POST', body: data, mode: 'no-cors' });
      form.reset();
      state.textContent = 'Fast geschafft! Schau in dein Postfach und bestätige deine Anmeldung ✦';
      if (window.fairyBurst) { const r = form.getBoundingClientRect(); window.fairyBurst(r.left + r.width / 2, r.top); }
    } catch (err) {
      state.textContent = 'Da ist etwas schiefgegangen. Versuch es gleich nochmal.';
    }
  });
})();

/* Nach dem Klick auf den Bestätigungslink kommt man mit ?fairyfam=willkommen zurück */
(() => {
  if (!/[?&]fairyfam=willkommen/.test(location.search)) return;
  const state = document.querySelector('#fairy-form .fairy__state');
  if (state) state.textContent = 'Willkommen in der Fairy-Fam! Du bist jetzt dabei ✦';
  const t = document.getElementById('toast');
  if (t) { t.textContent = 'willkommen in der fairy-fam ✦'; t.classList.add('is-on', 'show'); setTimeout(() => t.classList.remove('is-on', 'show'), 5000); }
  history.replaceState(null, '', location.pathname + location.hash);
})();
