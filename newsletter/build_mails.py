#!/usr/bin/env python3
"""Baut die Fairy-Fam-Mails (HTML für Brevo -> "Eigenen HTML-Code einfügen").
Aufruf: python3 newsletter/build_mails.py   -> schreibt newsletter/*.html
Bilder liegen unter https://bellimusik.de/assets/img/mail/ (kommen mit dem Website-Push online)."""
from pathlib import Path

IMG = "https://bellimusik.de/assets/img/mail"
NIGHT, MOSS, LILAC, ROSE, MIST, MUTED = "#03080a", "#121a17", "#c9a7ff", "#f2b8cf", "#ece4f5", "#b3a8c4"
SERIF = "'Cormorant Garamond', Cormorant, Georgia, 'Times New Roman', serif"

HEAD = f"""<!doctype html>
<html lang="de" xmlns="http://www.w3.org/1999/xhtml">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<meta name="supported-color-schemes" content="dark">
<title>{{title}}</title>
<style>
  @font-face {{ font-family: 'Cormorant Garamond'; font-style: italic; font-weight: 400;
    src: url(https://bellimusik.de/assets/fonts/cormorant-italic-latin.woff2) format('woff2'); }}
  body {{ margin:0; padding:0; background:{NIGHT}; }}
  a {{ color:{ROSE}; }}
  @media (max-width:620px) {{
    .wrap {{ width:100% !important; }}
    .pad {{ padding-left:22px !important; padding-right:22px !important; }}
    .h1 {{ font-size:36px !important; }}
    .soc td {{ display:inline-block !important; padding:6px 8px !important; }}
  }}
</style>
</head>
<body style="margin:0;padding:0;background:{NIGHT};">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;color:{NIGHT};">{{preheader}}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{NIGHT};background-image:radial-gradient(ellipse at 50% 0%, #2a1d44 0%, {NIGHT} 60%);">
<tr><td align="center" style="padding:34px 12px 40px;">
<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;">
"""

FOOT_SOCIAL = [
    ("tree", "alle links", "https://linktr.ee/ohhbelli"),
    ("headphones", "spotify", "https://open.spotify.com/intl-de/artist/5mP8f62pbhO2GlQI1I4yin"),
    ("notes", "apple music", "https://music.apple.com/de/artist/belli/1548826622"),
    ("play", "youtube", "https://www.youtube.com/@ohhbelli"),
    ("camera", "instagram", "https://www.instagram.com/ohhbelli/"),
    ("note", "tiktok", "https://www.tiktok.com/@ohhbelli"),
]


def stars(size=16):
    return (f'<p style="margin:0;font-family:{SERIF};font-size:{size}px;letter-spacing:10px;color:{ROSE};'
            f'text-align:center;">✦ ☾ ✦</p>')


def logo():
    return (f'<tr><td align="center" style="padding:6px 0 4px;">{stars()}</td></tr>'
            f'<tr><td align="center" style="padding:14px 0 6px;"><a href="https://bellimusik.de" style="text-decoration:none;">'
            f'<img src="{IMG}/logo-belli.png" width="190" alt="BELLI" style="display:block;width:190px;height:auto;border:0;"></a></td></tr>')


def card(inner, pad="38px 44px"):
    return (f'<tr><td style="padding:22px 0 0;">'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
            f'style="background:{MOSS};background-image:linear-gradient(180deg,rgba(107,63,160,.38),rgba(18,26,23,0) 70%);'
            f'border:1px solid rgba(201,167,255,.32);border-radius:22px;">'
            f'<tr><td class="pad" style="padding:{pad};">{inner}</td></tr></table></td></tr>')


def h1(text, align="center"):
    return (f'<h1 class="h1" style="margin:0;font-family:{SERIF};font-style:italic;font-weight:400;font-size:44px;'
            f'line-height:1.05;color:{MIST};text-align:{align};">{text}</h1>')


def h2(text):
    return (f'<h2 style="margin:0 0 10px;font-family:{SERIF};font-style:italic;font-weight:400;font-size:30px;'
            f'line-height:1.1;color:{MIST};">{text}</h2>')


def label(text, align="left"):
    return (f'<p style="margin:0 0 8px;font-family:Helvetica,Arial,sans-serif;font-size:11px;letter-spacing:4px;'
            f'text-transform:uppercase;color:{ROSE};text-align:{align};">{text}</p>')


def p(text, align="left", color=MIST, size=19):
    return (f'<p style="margin:0 0 14px;font-family:{SERIF};font-style:italic;font-size:{size}px;line-height:1.55;'
            f'color:{color};text-align:{align};">{text}</p>')


def button(text, href, align="center"):
    return (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="{align}" style="margin:22px auto 4px;">'
            f'<tr><td style="border-radius:999px;background:#6b3fa0;background-image:linear-gradient(100deg,#6b3fa0,#a7709f);'
            f'border:1px solid rgba(242,184,207,.6);">'
            f'<a href="{href}" style="display:inline-block;padding:15px 34px;font-family:Helvetica,Arial,sans-serif;font-size:13px;'
            f'letter-spacing:4px;text-transform:uppercase;color:#ffffff;text-decoration:none;">✦ {text} ✦</a></td></tr></table>')


def footer(unsub=True):
    cells = "".join(
        f'<td align="center" style="padding:0 9px;"><a href="{u}" style="text-decoration:none;color:{MUTED};">'
        f'<img src="{IMG}/{i}.png" width="28" height="28" alt="" style="display:block;margin:0 auto 6px;border:0;">'
        f'<span style="font-family:Helvetica,Arial,sans-serif;font-size:10px;letter-spacing:2px;text-transform:uppercase;'
        f'color:{MUTED};">{t}</span></a></td>' for i, t, u in FOOT_SOCIAL)
    small = f'font-family:Helvetica,Arial,sans-serif;font-size:11px;line-height:1.7;color:#7d748c;'
    out = (f'<tr><td align="center" style="padding:34px 0 6px;">'
           f'<table role="presentation" class="soc" cellpadding="0" cellspacing="0" border="0"><tr>{cells}</tr></table></td></tr>'
           f'<tr><td align="center" style="padding:24px 20px 0;{small}">')
    if unsub:
        out += ('du bekommst diese mail, weil du teil der fairy-fam bist.<br>'
                f'<a href="{{{{ unsubscribe }}}}" style="color:#a596b8;">hier abmelden</a> · ')
    out += (f'<a href="https://bellimusik.de/impressum.html" style="color:#a596b8;">impressum</a> · '
            f'<a href="https://bellimusik.de/datenschutz.html#newsletter" style="color:#a596b8;">datenschutz</a><br>'
            f'BELLI · bellimusik.de</td></tr>')
    return out


END = "</table></td></tr></table></body></html>\n"


def mail(title, preheader, body, unsub=True):
    return HEAD.replace("{title}", title).replace("{preheader}", preheader) + logo() + body + footer(unsub) + END


# 1 · Bestätigung (Double-Opt-in) — Brevo setzt den Link über {{ doubleoptin }} ein
confirm = mail(
    "bestätige deine anmeldung", "nur noch ein klick, dann bist du in der fairy-fam ✦",
    card(label("fairy-fam", "center") + h1("nur noch ein klick") +
         '<div style="height:18px"></div>' +
         p("hey du,<br>schön, dass du in den wald gefunden hast. bestätige kurz, dass du wirklich mails von BELLI bekommen möchtest – "
           "dann flattern neue songs, konzerte und kleine geheimnisse direkt zu dir.", "center") +
         button("anmeldung bestätigen", "{{ doubleoptin }}") +
         p("wenn du dich nicht angemeldet hast, ignorier diese mail einfach.", "center", MUTED, 15)),
    unsub=False)

# 2 · Willkommen (nach der Bestätigung)
welcome = mail(
    "willkommen in der fairy-fam", "du bist jetzt teil der fairy-fam ✦",
    card(label("willkommen", "center") + h1("willkommen in der fairy-fam") +
         '<div style="height:18px"></div>' +
         p("hey du fee,<br>ab jetzt bist du als erstes dabei: neue musik, konzerte in deiner nähe, merch und "
           "ein paar dinge, die es nur hier gibt. versprochen: keine flut, nur feenstaub, wenn es wirklich was gibt.", "center") +
         p("zum einstieg: meine debüt-ep <span style=\"color:" + ROSE + "\">„ich bleib hier“</span> – fünf songs übers bleiben und loslassen.", "center") +
         button("ep anhören", "https://open.spotify.com/intl-de/artist/5mP8f62pbhO2GlQI1I4yin") +
         p("alles liebe,<br>BELLI ✦", "center", MUTED, 17)))

# 3 · Newsletter-Vorlage zum Kopieren und Ausfüllen
news = mail(
    "fairy-fam · neuigkeiten aus dem wald", "[vorschautext: ein satz, der neugierig macht]",
    card(label("fairy-fam · [monat jahr]", "center") + h1("[überschrift]") +
         '<div style="height:18px"></div>' +
         p("hey du fee,<br>[ein paar persönliche sätze – was gerade los ist, woran du arbeitest, wie es dir geht.]", "center")) +
    card(f'<img src="{IMG}/ep-ichbleibhier.jpg" width="100%" alt="" '
         f'style="display:block;width:100%;height:auto;border-radius:12px;margin:0 0 22px;">' +
         label("neu") + h2("[titel – z. b. neue single]") +
         p("[zwei, drei sätze dazu. bild oben austauschen oder den block löschen.]") +
         button("jetzt anhören", "[link]", "left"), "28px 30px 34px") +
    card(label("feenkreis · live") + h2("konzerte") +
         ''.join(
             f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
             f'style="border-top:1px solid rgba(201,167,255,.2);"><tr>'
             f'<td style="padding:14px 0;font-family:Helvetica,Arial,sans-serif;font-size:12px;letter-spacing:3px;color:{ROSE};width:92px;">{d}</td>'
             f'<td style="padding:14px 0;font-family:{SERIF};font-style:italic;font-size:19px;color:{MIST};">{o}</td>'
             f'<td align="right" style="padding:14px 0;"><a href="[ticketlink]" style="font-family:Helvetica,Arial,sans-serif;font-size:11px;'
             f'letter-spacing:3px;text-transform:uppercase;color:{LILAC};text-decoration:none;">tickets ✦</a></td></tr></table>'
             for d, o in [("[TT.MM.]", "[stadt · location]"), ("[TT.MM.]", "[stadt · location]")]) +
         p('<a href="https://www.bandsintown.com/a/15575670" style="color:' + LILAC + ';">alle termine auf bandsintown</a>', size=15)) +
    card(label("aus dem wald") + p("[kleines extra: ein foto aus dem studio, eine lyric-zeile, merch-news, eine frage an die fairy-fam …]") +
         p("alles liebe,<br>BELLI ✦", color=MUTED, size=17)))

out = Path(__file__).parent
(out / "1_bestaetigung.html").write_text(confirm, encoding="utf-8")
(out / "2_willkommen.html").write_text(welcome, encoding="utf-8")
(out / "3_newsletter_vorlage.html").write_text(news, encoding="utf-8")
print("ok")
