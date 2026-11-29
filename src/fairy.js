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
      await fetch(action, { method: 'POST', body: data, mode: 'no-cors' });
      form.reset();
      state.textContent = 'Fast geschafft! Schau in dein Postfach und bestätige deine Anmeldung ✦';
      if (window.fairyBurst) { const r = form.getBoundingClientRect(); window.fairyBurst(r.left + r.width / 2, r.top); }
    } catch (err) {
      state.textContent = 'Da ist etwas schiefgegangen. Versuch es gleich nochmal.';
    }
  });
})();
