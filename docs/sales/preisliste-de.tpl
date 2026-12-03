<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<title>Azolute Preisliste Deutschland</title>
<!-- Source of docs/sales/azolute-preisliste-de.pdf (kept as .tpl: every .html in the repo is deployed). Rebuild: node docs/sales/build-preisliste.cjs
     Prices: docs/azolute-market-research-2026.md (German card) and ecosystem.html. -->
<style>
@font-face { font-family: "Inter"; font-weight: 400; src: url("../../fonts/inter-400.woff2") format("woff2"); }
@font-face { font-family: "Inter"; font-weight: 500; src: url("../../fonts/inter-500.woff2") format("woff2"); }
@font-face { font-family: "Inter"; font-weight: 600; src: url("../../fonts/inter-600.woff2") format("woff2"); }
@font-face { font-family: "Space Grotesk"; font-weight: 600; src: url("../../fonts/space-grotesk-600.woff2") format("woff2"); }
@font-face { font-family: "Space Grotesk"; font-weight: 700; src: url("../../fonts/space-grotesk-700.woff2") format("woff2"); }

:root {
  --ink: #14121f; --soft: #4a4760; --faint: #7a7790; --line: #e4e1ee;
  --accent: #6d3ee6; --accent-soft: #f2edff; --planned: #8a8799;
}
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; }
body {
  width: 210mm; height: 297mm; padding: 11mm 14mm 9mm;
  font-family: "Inter", system-ui, sans-serif; font-size: 8.5pt; line-height: 1.36;
  color: var(--ink); background: #fff;
  display: flex; flex-direction: column;
}
h1, h2, h3, .amount { font-family: "Space Grotesk", "Inter", sans-serif; }

header { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2px solid var(--ink); padding-bottom: 3mm; margin-bottom: 4mm; }
.brand { font-family: "Space Grotesk", sans-serif; font-weight: 700; font-size: 20pt; letter-spacing: -0.02em; }
.brand span { color: var(--accent); }
header h1 { font-size: 13pt; font-weight: 600; margin: 1mm 0 0; }
.stand { text-align: right; color: var(--soft); font-size: 8.4pt; }

.lead { font-size: 9.2pt; color: var(--soft); margin: 0 0 4mm; max-width: 165mm; }

.main { display: grid; grid-template-columns: 1.15fr 1fr; gap: 4mm; margin-bottom: 4mm; }
.card { border: 1px solid var(--line); border-radius: 3mm; padding: 3.8mm 4.5mm; }
.card.featured { border: 1.5px solid var(--accent); background: linear-gradient(180deg, var(--accent-soft), #fff 45%); }
.card h2 { font-size: 12.5pt; margin: 0; }
.tag { color: var(--soft); margin: 0.5mm 0 2.5mm; }
.price { display: flex; align-items: baseline; gap: 2mm; }
.amount { font-size: 20pt; font-weight: 700; letter-spacing: -0.02em; }
.per { color: var(--soft); }
.setup { color: var(--soft); margin: 0.3mm 0 2.4mm; padding-bottom: 2.4mm; border-bottom: 1px solid var(--line); }
ul { list-style: none; padding: 0; margin: 0; }
li { position: relative; padding-left: 4.5mm; margin-bottom: 0.9mm; }
li::before { content: ""; position: absolute; left: 0; top: 1.6mm; width: 2mm; height: 2mm; border-radius: 50%; background: var(--accent); top: 1.25mm; }
.from { color: var(--accent); font-weight: 600; white-space: nowrap; }
.note { color: var(--faint); font-size: 8pt; margin-top: 2.5mm; }

.side { display: flex; flex-direction: column; gap: 4mm; }
.planned { border-style: dashed; }
.planned h2, .planned .amount { color: var(--planned); }
.badge { display: inline-block; font-size: 7.6pt; font-weight: 600; letter-spacing: 0.04em; text-transform: uppercase; color: var(--planned); border: 1px solid var(--line); border-radius: 1mm; padding: 0.3mm 1.5mm; margin-bottom: 1.5mm; }
.card.small .amount { font-size: 16pt; }

h3 { font-size: 10.5pt; margin: 0 0 2mm; }
table { width: 100%; border-collapse: collapse; }
td { padding: 1.2mm 0; border-bottom: 1px solid var(--line); vertical-align: top; }
td.p { text-align: right; white-space: nowrap; font-weight: 600; padding-left: 4mm; }
td small { color: var(--soft); font-size: 8pt; }

.terms { margin-top: 3.5mm; display: grid; grid-template-columns: 1fr 1fr; gap: 1mm 6mm; color: var(--soft); font-size: 8.2pt; }
.terms li::before { background: var(--faint); width: 1.6mm; height: 1.6mm; top: 1.7mm; }

footer { margin-top: auto; border-top: 1px solid var(--line); padding-top: 3mm; display: flex; justify-content: space-between; color: var(--soft); font-size: 8.2pt; }
footer strong { color: var(--ink); }
</style>
</head>
<body>

<header>
  <div>
    <div class="brand">Azolute<span>.</span></div>
    <h1>Preisliste für Cafés, Restaurants und Bars</h1>
  </div>
  <div class="stand">Stand: Januar 2027<br>Alle Preise netto in Euro</div>
</header>

<p class="lead">Ihre Reservierungen und Gästenachrichten auf WhatsApp: sofort beantwortet, mit einem Tipp von Ihnen bestätigt. Eingerichtet und betreut von uns, auf Deutsch. Ein fester Preis für jeden Betrieb.</p>

<div class="main">
  <section class="card featured">
    <h2>Buchungsdesk</h2>
    <p class="tag">Für ein Café, ein Restaurant oder eine Bar</p>
    <div class="price"><span class="amount">199 €</span><span class="per">pro Monat</span></div>
    <p class="setup">+ 990 € einmalige Einrichtung</p>
    <ul>
      <li>Reservierungsanfragen von Ihrer Website direkt auf Ihr WhatsApp, mit Bestätigen und Ablehnen per Tipp. Ohne Ihren Tipp wird nichts bestätigt</li>
      <li>Ihr Gast bekommt sofort Bescheid: Bestätigung, oder eine freundliche Absage mit Ihrer Telefonnummer</li>
      <li>Kurze Vorstellung für neue Gäste, mit dem Hinweis, dass ein automatischer Assistent schreibt</li>
      <li>Antworten Ihrer Gäste gehen nicht verloren: Wir sehen sie und leiten sie an Sie weiter</li>
      <li>Überwachung: Kommt eine Nachricht nicht an, kümmern wir uns darum</li>
      <li>Auftragsverarbeitungsvertrag (AVV) nach Art. 28 DSGVO; Einrichtung, Test und Betreuung durch uns</li>
      <li>Rückruf per WhatsApp bei verpassten Anrufen <span class="from">ab März 2027</span></li>
      <li>Tagesbericht am Morgen mit Anfragen und Buchungen <span class="from">ab März 2027</span></li>
    </ul>
    <p class="note">Die WhatsApp-Gebühren zahlt Ihr Betrieb direkt an Meta, ohne Aufschlag von uns (derzeit knapp 5 Cent pro Bestätigung).</p>
  </section>

  <div class="side">
    <section class="card small">
      <h2>Content-Zusatzpaket</h2>
      <p class="tag">Für Kunden des Buchungsdesks</p>
      <div class="price"><span class="amount">290 €</span><span class="per">pro Monat</span></div>
      <p class="setup">oder 390 € mit 2 KI-Reels · keine Einrichtungsgebühr</p>
      <ul>
        <li>8 Instagram-Beiträge und 8 Stories im Monat, in Ihrem Ton</li>
        <li>Jeder Beitrag kommt vorab auf Ihr WhatsApp: Freigeben, Ändern oder Überspringen</li>
        <li>Nichts erscheint ohne Ihre Freigabe</li>
        <li>Echte Gerichte zeigen wir mit Ihren eigenen Fotos</li>
      </ul>
    </section>

    <section class="card small planned">
      <span class="badge">Geplant ab 2. Halbjahr 2027</span>
      <h2>Buchungsdesk + Telefon</h2>
      <div class="price"><span class="amount">349 €</span><span class="per">pro Monat</span></div>
      <p class="setup">+ 1.490 € einmalige Einrichtung</p>
      <ul>
        <li>Alles aus dem Buchungsdesk</li>
        <li>KI-Telefonassistent, der sich als KI vorstellt und bei Bedarf an einen Menschen übergibt</li>
        <li>Bewertungsanfragen an jeden Gast</li>
      </ul>
      <p class="note">Noch nicht buchbar. Interesse vormerken: miras@azolute.one</p>
    </section>
  </div>
</div>

<h3>Websites und Einzelleistungen</h3>
<table>
  <tr><td>Buchungsfertige Website<br><small>Eine Seite mit Reservierungsformular für den Buchungsdesk, Impressum und Datenschutzerklärung</small></td><td class="p">1.490 €</td></tr>
  <tr><td>Business-Website<br><small>5 bis 8 Seiten</small></td><td class="p">2.900 €</td></tr>
  <tr><td>KI-Produktvideo, 60 bis 90 Sekunden<br><small>Drehbuch, KI-Bilder, Sprecherstimme, Untertitel, 2 Korrekturrunden</small></td><td class="p">1.490 €<br><small>3 Videos: 3.900 €</small></td></tr>
  <tr><td>Pflege und Hosting<br><small>Updates, Sicherungen, 30 Minuten Änderungen im Monat</small></td><td class="p">49 € / Monat<br><small>Shop: 99 € / Monat</small></td></tr>
  <tr><td>Änderungen außerhalb des Umfangs</td><td class="p">90 € / Stunde</td></tr>
</table>

<ul class="terms">
  <li>Alle Preise netto, zzgl. 19 % USt., soweit sie anfällt</li>
  <li>3 Monate Mindestlaufzeit, danach monatlich kündbar</li>
  <li>15 % Rabatt bei Zahlung für ein Jahr im Voraus</li>
  <li>Monatlich im Voraus per SEPA-Lastschrift</li>
  <li>Jeder weitere Standort: +50 % auf den Monatspreis</li>
  <li>Angebote gelten 14 Tage</li>
  <li>Website-Projekte: 50 % zum Start, 30 % bei der Vorschau, 20 % bei Abnahme</li>
  <li>Preisänderungen nur zum 1. Januar und 1. Juli, mit Ankündigung</li>
</ul>

<footer>
  <span><strong>Azolute</strong> · miras@azolute.one</span>
  <span>azolute.one/de/index.html</span>
</footer>

</body>
</html>
