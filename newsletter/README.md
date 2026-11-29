# Fairy-Fam Newsletter (Brevo)

Drei Mail-Vorlagen im Website-Look. HTML-Code jeweils in Brevo unter
„Vorlage erstellen → Eigenen HTML-Code einfügen“ kopieren.

| Datei | Wofür in Brevo |
|---|---|
| `1_bestaetigung.html` | Double-Opt-in-Bestätigungsmail des Anmeldeformulars (Link: `{{ doubleoptin }}`) |
| `2_willkommen.html` | Abschluss-/Willkommensmail nach der Bestätigung |
| `3_newsletter_vorlage.html` | Vorlage für jede neue Fairy-Fam-Mail – Texte in [eckigen Klammern] ersetzen |

Abmeldelink: `{{ unsubscribe }}` (setzt Brevo automatisch ein).
Bilder liegen unter `site/assets/img/mail/` und sind nach dem Push online.
Änderungen am Design: `newsletter/build_mails.py` anpassen und `python3 newsletter/build_mails.py` ausführen.

## Website-Formular verbinden

1. In Brevo ein Anmeldeformular anlegen (Kontakte → Formulare), Double-Opt-in aktivieren, Bestätigungsmail = Vorlage 1.
2. Unter „Teilen“ den Formular-Link kopieren (`https://….sibforms.com/serve/…`).
3. In `site/index.html` bei `<form id="fairy-form" data-action="">` den Link zwischen die Anführungszeichen setzen, committen, pushen.

Solange `data-action` leer ist, öffnet der Button eine Anmelde-Mail an info@bellimusik.de.
