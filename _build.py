#!/usr/bin/env python3
"""Erzeugt die Unterseiten der Physio-Aktiv-Demo aus gemeinsamen Bausteinen."""
import os

NAV = [("index.html", "Start"), ("physiotherapie.html", "Physiotherapie"), ("rueckentraining.html", "Rückentraining"),
       ("fitness.html", "Fitness"), ("kurse.html", "Kurse & Reha"), ("ernaehrung.html", "Ernährung"),
       ("team.html", "Team"), ("karriere.html", "Karriere"), ("kontakt.html", "Kontakt")]

PLAY = '<svg viewBox="0 0 60 60" aria-hidden="true"><circle cx="30" cy="30" r="29" fill="#f2802b"/><path d="M24 19l17 11-17 11z" fill="#1f1206"/></svg>'


def head(title, desc, fn):
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://hannes0777.github.io/physio-aktiv/{'' if fn == 'index.html' else fn}">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="css/fonts/pjs-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/fonts.css">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
"""


def header(cur):
    links = "\n      ".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a>' for h, t in NAV)
    return f"""<header class="top">
  <div class="r1">
    <a class="logo" href="index.html" aria-label="Physio-Aktiv Startseite"><img src="img/logo.png" alt="Physio-Aktiv – Physiotherapie + Med. Fitness" width="148" height="40"></a>
    <div class="reach"><a class="tel" href="tel:+497181253232"><small>Anrufen</small>07181 253232</a><a class="btn acc" href="kontakt.html#termin">Termin anfragen</a></div>
    <button class="burger" id="burger" aria-expanded="false" aria-controls="menu" aria-label="Menü öffnen">☰</button>
  </div>
  <nav class="menu" id="menu" aria-label="Hauptmenü">
      {links}
    </nav>
</header>
"""


FOOT = """<footer>
  <div class="wrap">
    <div>
      <h4>Physio-Aktiv · Fitness-Aktiv · Reha-Aktiv e.V.</h4>
      <p style="margin:0">Arnoldstr. 5, 73614 Schorndorf<br>07181 253232 · info@p-aktiv.de</p>
      <p style="margin:10px 0 0">Mo/Mi 7–20 · Di/Do 8–21 · Fr 7–18 (nur Fitness) · Sa/So 9–13 Uhr</p>
    </div>
    <div><h4>Therapie</h4><a href="physiotherapie.html">Physiotherapie</a><a href="physiotherapie.html#hausbesuche">Hausbesuche</a><a href="rueckentraining.html">DAVID Rückentraining</a><a href="physiotherapie.html#videos">Übungsvideos</a></div>
    <div><h4>Training</h4><a href="fitness.html">Medizinische Fitness</a><a href="kurse.html">Präventionskurse</a><a href="kurse.html#rehasport">Rehasport</a><a href="kurse.html#trena">T-RENA</a><a href="ernaehrung.html">Ernährung</a></div>
    <div><h4>Praxis</h4><a href="team.html">Team</a><a href="karriere.html">Karriere</a><a href="kontakt.html">Kontakt</a><a href="https://physiocare-pflaumer.de">Physiocare-Pflaumer</a></div>
    <div class="base"><span>© Physio-Aktiv Schorndorf · <a href="impressum.html">Impressum</a> · <a href="datenschutz.html">Datenschutz</a> · <a href="https://www.webdesign-ehmann.de" target="_blank" rel="noopener">Erstellt von Webdesign Ehmann</a></span><span>Demo, Inhalte vorläufig.</span></div>
  </div>
</footer>
<script src="js/site.js"></script>
</body>
</html>
"""


def phead(img, alt, crumb, kick, title, text, extra=""):
    return f"""<section class="phead">
  <img src="img/{img}.jpg" alt="{alt}">
  <div class="wrap">
    <div class="crumb"><a href="index.html">Start</a> / {crumb}</div>
    <span class="kick">{kick}</span>
    <h1>{title}</h1>
    <p>{text}</p>{extra}
  </div>
</section>
"""


def cta(title, text, thema="", btn="Termin anfragen"):
    return f"""<section class="band" style="padding-top:0">
  <div class="wrap cta">
    <div><h2>{title}</h2><p>{text}</p></div>
    <div class="acts" style="margin:0"><a class="btn acc" href="kontakt.html#termin">{btn}</a><a class="btn ghost" href="tel:+497181253232">07181 253232</a></div>
  </div>
</section>
"""


LD = r"""<script type="application/ld+json">
{"@context":"https://schema.org","@type":"PhysicalTherapy","name":"Physio-Aktiv Schorndorf","url":"https://hannes0777.github.io/physio-aktiv/","image":"https://hannes0777.github.io/physio-aktiv/img/logo.png","telephone":"+49 7181 253232","email":"info@p-aktiv.de","address":{"@type":"PostalAddress","streetAddress":"Arnoldstr. 5","postalCode":"73614","addressLocality":"Schorndorf","addressCountry":"DE"},"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Wednesday"],"opens":"07:00","closes":"20:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":["Tuesday","Thursday"],"opens":"08:00","closes":"21:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Friday","opens":"07:00","closes":"18:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":["Saturday","Sunday"],"opens":"09:00","closes":"13:00"}]}
</script>
"""


def page(fn, title, desc, body):
    with open(fn, "w", encoding="utf-8") as f:
        f.write(head(title, desc, fn) + (LD if fn == "index.html" else "") + header(fn) + body + FOOT)


# ---------------------------------------------------------------- Start
TEAM_PICS = ["t24", "t25", "t26", "t27", "t28", "t29", "t30", "t31", "t32", "t33", "t34", "t12"]
reel = "".join(f'<figure><img src="img/{p}.jpg" alt="Mitglied des Physio-Aktiv-Teams"></figure>' for p in TEAM_PICS)
REEL = f"""<div class="reel" id="reel" tabindex="0" aria-label="Teamfotos">{reel}</div>
    <div class="reelnav"><button type="button" id="prev" aria-label="Zurück">←</button><button type="button" id="next" aria-label="Weiter">→</button></div>"""

page("index.html", "Physio-Aktiv Schorndorf – Physiotherapie & Medizinische Fitness",
     "Physio-Aktiv in Schorndorf: Physiotherapie, Medizinische Fitness, DAVID Rückentraining und Rehasport mit Reha-Aktiv e.V.",
     f"""<section class="hero">
  <img src="img/p02.jpg" alt="Therapeut im Gespräch mit einem Patienten im Trainingsbereich">
  <div class="wrap">
    <div class="txt">
      <span class="kick">Physiotherapie + Medizinische Fitness in Schorndorf</span>
      <h1>Wieder schmerzfrei <em>aktiv</em> werden.</h1>
      <p>Auf dem Rezept steht Physiotherapie, im Plan steht Training: In der Arnoldstraße 5 in Schorndorf geht beides ineinander über. 20 Menschen betreuen Sie, vom ersten Termin bis zum Rehasport im Verein.</p>
      <div class="acts"><a class="btn acc" href="kontakt.html#termin">Termin anfragen</a><a class="btn ghost" href="tel:+497181253232">07181 253232</a></div>
      <div class="status"><span class="dot" id="dot"></span><span id="statusText">Öffnungszeiten werden geladen</span></div>
    </div>
  </div>
</section>
<div class="ticker" aria-hidden="true"><div class="run" id="ticker"></div></div>

<section class="band">
  <div class="wrap">
    <span class="kick">Alles unter einem Dach</span>
    <h2>Rezept, Training, Rehasport: alles in der Arnoldstraße.</h2>
    <p class="lead">Wer mit Rezept kommt, kann im selben Haus ins Gerätetraining wechseln und danach in die Rehasport-Gruppe des Reha-Aktiv e.V. Die Wege bleiben kurz, die Therapeuten kennen Sie schon.</p>
    <div class="tiles trio">
      <a class="tile" href="physiotherapie.html"><img src="img/p08.jpg" alt="Physiotherapeut behandelt Patienten auf der Matte"><div class="c"><span class="tag">Physio-Aktiv</span><h3>Physiotherapie</h3><p>Über 18 Behandlungsformen, auf Rezept, privat und als Hausbesuch.</p><b>Zu den Behandlungen →</b></div></a>
      <a class="tile" href="fitness.html"><img src="img/p23.jpg" alt="Trainingsfläche mit medizinischen Fitnessgeräten"><div class="c"><span class="tag">Fitness-Aktiv</span><h3>Medizinische Fitness</h3><p>Training mit Physiotherapeuten an Ihrer Seite und kostenlosem Probetraining.</p><b>Zum Training →</b></div></a>
      <a class="tile" href="kurse.html#rehasport"><img src="img/p03.jpg" alt="Gruppe beim Rehasport auf Matten"><div class="c"><span class="tag">Reha-Aktiv e.V.</span><h3>Rehasport Orthopädie</h3><p>Gemeinsam in der Gruppe, mehrmals pro Woche, mit unserem Sportverein.</p><b>Zum Rehasport →</b></div></a>
    </div>
  </div>
</section>

<section class="band sky">
  <div class="wrap split">
    <div class="photo"><img src="img/p00.jpg" alt="Therapeut mobilisiert das Bein einer Patientin"></div>
    <div>
      <span class="kick">Unsere Praxis</span>
      <h2>Erst die Ursache suchen, dann behandeln.</h2>
      <p class="lead">So unterschiedlich Beschwerden sind, so unterschiedlich ist auch die Therapie. Wir suchen die Ursache und nutzen nach neuesten wissenschaftlichen Erkenntnissen die natürlichen Heilungsprozesse Ihres Körpers.</p>
      <p class="mute">Neben der klassischen Physiotherapie bieten wir medizinisches Fitnesstraining und Gruppentherapien an. Gemeinsam mit anderen etwas für die eigene Gesundheit zu tun, macht Spaß und motiviert.</p>
      <div class="acts"><a class="btn dark" href="physiotherapie.html">Alle Behandlungen</a><a class="btn line" href="team.html">Unser Team</a></div>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="wrap split">
    <div>
      <span class="kick">FPZ-Erfahrung trifft DAVID Health</span>
      <h2>Ein starker Rücken lässt sich messen.</h2>
      <p class="lead">Computergestützte Kraftanalyse, fünf spezialisierte Geräte und Physiotherapeuten, die Sie durchgehend begleiten.</p>
      <p class="facts">An <b>5 DAVID-Geräten</b> trainieren Sie etwa <b>3 Monate</b>, begleitet von Therapeuten mit über <b>10 Jahren</b> FPZ-Erfahrung.</p>
      <a class="btn acc" href="rueckentraining.html">Mehr zum Rückentraining</a>
    </div>
    <div class="collage">
      <img src="img/p35.jpg" alt="Training am DAVID-Rückengerät">
      <img src="img/p04.jpg" alt="Therapeutin begleitet das Training am DAVID-Gerät">
      <img src="img/p37.jpg" alt="Bildschirm der DAVID-Kraftanalyse">
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <span class="kick">Noch mehr für Ihre Gesundheit</span>
    <h2>Kurse, Reha-Nachsorge und Ernährung.</h2>
    <div class="rows">
      <a href="kurse.html"><img src="img/p16.jpg" alt="Kursgruppe bei Übungen auf der Matte" width="132" height="92" loading="lazy"><div><h3>Präventionskurse</h3><p>Von der Krankenkasse bezuschusst.</p></div><span class="tag">ab 139 €</span></a>
      <a href="kurse.html#trena"><img src="img/p15.jpg" alt="Einweisung an einem Trainingsgerät" width="132" height="92" loading="lazy"><div><h3>T-RENA & RV-Fit</h3><p>Training nach der Reha.</p></div><span class="tag">DRV</span></a>
      <a href="ernaehrung.html"><img src="img/e1.jpg" alt="Zwei Personen mit Salatschüsseln" width="132" height="92" loading="lazy"><div><h3>HappyFigur</h3><p>8 Wochen Ernährungskurs.</p></div><span class="tag">bis 100 % Zuschuss</span></a>
      <a href="physiotherapie.html#hausbesuche"><img src="img/p22.jpg" alt="Physiotherapeut mit Klemmbrett" width="132" height="92" loading="lazy"><div><h3>Hausbesuche</h3><p>Auch im Seniorenheim.</p></div><span class="tag">nachmittags</span></a>
    </div>
  </div>
</section>

<section class="band promo">
  <div class="wrap">
    <div class="box"><span class="k">Herbstaktion</span><h3>Startpaket geschenkt</h3><p>Für alle Fitness-Neukunden, die jetzt bei Fitness-Aktiv starten.</p></div>
    <div class="box"><span class="k">Kunden werben Kunden</span><h3>Ein Gratismonat für Sie</h3><p>Bringen Sie Freunde mit: Für jedes neue Mitglied schenken wir Ihnen einen Monat.</p></div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <span class="kick">Das sind wir</span>
    <h2>20 Menschen, die Sie bewegen.</h2>
    {REEL}
    <div class="acts"><a class="btn dark" href="team.html">Das ganze Team kennenlernen</a></div>
  </div>
</section>

<section class="band sky">
  <div class="wrap split">
    <div>
      <span class="kick">Neu in Schorndorf</span>
      <h2>Unsere zweite Praxis: Physiocare-Pflaumer</h2>
      <p class="lead">In der Heinrich-Talmon-Groß-Straße 46 behandeln Lisa Hogh (Mo–Do vormittags) und Jochen Pflaumer (Di vormittags, Mo und Do nachmittags).</p>
      <p class="mute">Termine bucht man dort online oder über die Telefon-Assistentin Ella unter 07181 2627422. Alternativ per E-Mail an Praxis@Physiocare-Pflaumer.de.</p>
      <div class="acts"><a class="btn dark" href="https://physiocare-pflaumer.de">Zu Physiocare-Pflaumer</a></div>
    </div>
    <div class="photo"><img src="img/p01.jpg" alt="Physiotherapeutin behandelt den Nacken einer Patientin"></div>
  </div>
</section>
""" + cta("Ein Anruf genügt.", "Montag und Mittwoch ab 7 Uhr, Dienstag und Donnerstag ab 8 Uhr ist jemand am Telefon."))

# ---------------------------------------------------------------- Physiotherapie
T = [
 ("Bewegung", "Krankengymnastik", "Nach Befund, Krankheitsbild und Alter",
  "<p>Jede krankengymnastische Behandlung orientiert sich an einer anatomisch richtigen Körperhaltung, an ökonomischen Bewegungsabläufen und geordneten Körperfunktionen. Grundlage ist ein Behandlungsplan, der sich aus Befund, Krankheitsbild, Beruf, Alter, Allgemeinzustand und Ihrer persönlichen Situation ergibt.</p><p>Wir setzen Krankengymnastik nicht nur bei Problemen von Muskeln, Knochen und Gelenken ein, sondern auch in der Neurologie (z. B. Schlaganfall, Multiple Sklerose), der Inneren Medizin (Atemwege, Herz-Kreislauf, Rheuma), der Gynäkologie (Geburtsvor- und -nachbereitung, Beckenboden), der Urologie (Inkontinenz) und der Kinderheilkunde. Wichtig: regelmäßige Hausaufgabenübungen.</p>"),
 ("Bewegung", "Krankengymnastik am Gerät (KGG)", "Reha nach OP, Knochenbrüchen und Gelenkverletzungen",
  "<p>Ein wichtiges Element der Rehabilitation, aber auch der Vorbeugung von Verschleiß- und Rückenerkrankungen. Wir arbeiten mit medizinischen Trainingsgeräten, Zugapparaten und Kleingeräten wie Hanteln und Gummibändern an Kraft, Ausdauer und Koordination.</p><p>Die medizinische Trainingstherapie (MTT) nutzt Methoden aus dem Profisport, wie sie Physiotherapeuten auch bei Vereinen wie dem VfB Stuttgart, dem BVB oder dem FC Bayern einsetzen. Ob Bandscheibe, Kreuzband, künstliche Hüfte oder Schultersehne: Die MTT hat das passende Programm. Im Anschluss empfehlen wir das medizinische Fitnesstraining in Kleingruppen.</p>"),
 ("Bewegung", "Sportphysiotherapie", "Schnell und sicher zurück in Training und Wettkampf",
  "<p>Behandlung und Rehabilitation verletzter Sportlerinnen und Sportler, dazu Trainingsplanung für gesunde Sportler und Regeneration nach intensiven Belastungen.</p><ul><li><b>Muskel- und Sehnenverletzungen:</b> Zerrung, Muskelfaserriss, Achillessehne, Patellaspitzensyndrom, Tennis- und Golferarm, Werferschulter</li><li><b>Bänderrisse und Knochenbrüche:</b> z. B. Kreuzbandriss, Außenbandriss, Sprunggelenk, Schultereckgelenk, nach OP oder konservativ</li><li><b>Gelenkverletzungen:</b> Stauchung, Kapselverletzung, Schleimbeutelentzündung, Arthrose, Überlastung</li></ul><p>Eingesetzt werden u. a. Fasziendistorsionsmodell (FDM), Sportmassage, Trainingstherapie, Manuelle Therapie und Lymphdrainage.</p>"),
 ("Bewegung", "Beckenbodengymnastik", "Stark und straff, auch vorbeugend",
  "<p>Nach einer kurzen Erklärung folgen Wahrnehmungsübungen. Wer den Beckenboden gezielt anspannen kann, trainiert mit vielfältigen Übungen, im Liegen, auf dem Gymnastikball oder im Alltag. Ein gut funktionierender Beckenboden erleichtert das Wasserhalten, stabilisiert die Lendenwirbelsäule und stützt die inneren Organe.</p>"),
 ("Bewegung", "Atemtherapie", "Für Lunge und Atemwege",
  "<p>Passive und aktive Maßnahmen zur Regulierung der Atemfunktion, vorbeugend und behandelnd. Ziele sind Lungenentzündungen vorzubeugen, Schleim zu lösen und ein stabiles Bronchialsystem aufzubauen, etwa bei chronischer Bronchitis oder Asthma. Atemtraining stärkt die Atemmuskulatur und verbessert die Lungenkapazität. Wir empfehlen auch ein kleines Atemgerät für zu Hause.</p>"),
 ("Bewegung", "Schlingentisch / Extension", "Entlastung wie im Wasser",
  "<p>Mit Schlingen und Seilen werden Arme, Beine, Becken oder der ganze Körper aufgehängt. Die Entlastung mit leichter Bewegung entspannt, mobilisiert die Bandscheiben und lindert Schmerzen. Bei der Extension wird zusätzlich ein sanfter Zug erzeugt. Die Schlingen dienen auch als Slingtrainer für Stabilisationsübungen.</p>"),
 ("Manuell", "Manuelle Therapie", "Blockierte Gelenke lösen",
  "<p>Mit speziellen Untersuchungs- und Behandlungstechniken aus einer mehrjährigen Zusatzausbildung finden wir blockierte Gelenke, die Bewegung einschränken oder schmerzhaft machen. Wir lösen sie, suchen nach der Ursache und arbeiten an Haltungsmustern, auch am Arbeitsplatz und beim Hobby. Behandelt werden Gelenke, Bindegewebe, Faszien, Bänder, Sehnen, Muskeln und Nerven.</p>"),
 ("Manuell", "Klassische Massage", "Lockert Verspannungen",
  "<p>Die klassische Massage löst verspannte Muskulatur, fördert die Durchblutung und unterstützt die Regeneration. Sie ist auf Rezept, privat und als Hausbesuch möglich.</p>"),
 ("Manuell", "Manuelle Lymphdrainage", "Das Mittel gegen Ödeme",
  "<p>Eine sehr sanfte Technik, mit der gestaute Lymphflüssigkeit abtransportiert wird, etwa nach Operationen, nach Tumorbehandlungen mit Lymphknotenentfernung, bei Thrombosen oder Venenschwäche. Zuerst werden die Lymphknoten aktiviert, dann wird das Gewebe mit kreisenden und pumpenden Griffen entstaut.</p><p>Bei Beinödemen folgt immer eine Kompressionsbandage oder ein Kompressionsstrumpf. Die Schwellung geht zurück, Spannungsschmerzen lassen nach, Gelenke werden beweglicher und belastbarer.</p>"),
 ("Manuell", "Bindegewebsmassage", "Über die Reflexzonen wirken",
  "<p>Mit ziehenden Bindegewebs- und Faszientechniken werden die Reflexzonen des Körpers behandelt, bei Rückenbeschwerden ebenso wie bei Muskel- und Gelenkbeschwerden der Arme und Beine. Über die Reflexbögen wirkt sie auch auf innere Organe, Wirbelsäule und Bandscheiben.</p>"),
 ("Manuell", "CMD-Kiefergelenksbehandlung", "Bei Kiefer-, Kopf- und Nackenschmerzen",
  "<p>Behandlung von Funktionsstörungen des Kiefergelenks: Schmerzen im Kiefer oder der Kaumuskulatur, Knirschen oder Knacken, eingeschränkte Mundöffnung. Auch Kopf- und Rückenschmerzen können Folge einer Craniomandibulären Dysfunktion sein, etwa nach Zahnbehandlungen, bei Beckenschiefstand oder Problemen der Halswirbelsäule.</p>"),
 ("Neurologie", "Bobath-Therapie", "Nach Schlaganfall und bei neurologischen Erkrankungen",
  "<p>Ein bewährtes Konzept für angeborene oder erworbene Bewegungs- und Entwicklungsstörungen, bei Kindern und Erwachsenen. Es beruht auf der Fähigkeit des Gehirns, sich umzuorganisieren: Gesunde Hirnregionen können Aufgaben neu lernen. Durch gezieltes, wiederholtes Üben werden Bewegungsabläufe neu gebahnt und der Muskeltonus verbessert.</p><p>Eingesetzt wird Bobath u. a. bei Schlaganfall, Multipler Sklerose, Schädel-Hirn-Trauma, Morbus Parkinson und Nervenschädigungen. Im Mittelpunkt stehen Alltagsbewegungen.</p>"),
 ("Neurologie", "PNF-Behandlung", "Optimale Bewegungsmuster fördern",
  "<p>Mit gezielten Reizen und Widerständen werden optimale Bewegungsmuster gefördert, besonders bei neurologischen Störungen. Der Therapeut führt die Bewegung mit den Händen oder setzt einen Widerstand. Die starken Muskeln einer Muskelkette helfen dem schwachen Muskel, sich gezielt aufzubauen.</p>"),
 ("Ergänzend", "Elektrotherapie / Ultraschall", "Wie im Profisport",
  "<p><b>Elektrotherapie:</b> Über Elektroden fließt Heilstrom durch den Körper, mit unterschiedlichen Programmen je nach Beschwerde: Lähmungen, Muskelschwäche, Verspannungen, Verletzungen, Schmerzen, Entzündungen und Durchblutungsstörungen.</p><p><b>Ultraschall:</b> Ein Schallkopf wird mit Gel über die Haut bewegt und erzeugt Tiefenwärme, bei Entzündungen, Verspannungen, Verletzungen und Schmerzen.</p>"),
 ("Ergänzend", "Sport- und Kinesiotaping", "Unterstützende Klebetechniken",
  "<p>Kinesiotapes werden seit den 1980er-Jahren erfolgreich eingesetzt, bei Verspannungen, Band- und Sehnenproblemen, Sportverletzungen, Kopfschmerzen, Bandscheibenschäden und Lymphödemen. Sie fördern die Durchblutung und unterstützen das Lymphsystem. Zusätzlich bieten wir Fascial Performance und Sporttapes an.</p>"),
 ("Ergänzend", "Kältetherapie / Heiße Rolle", "Natürliche thermische Wirkung",
  "<p>Kälte und Wärme lindern Schmerzen und hemmen Entzündungen. Nach einer Knieoperation wird meist erst gekühlt (5–10 Minuten) und später auf die Heiße Rolle umgestiegen: ein fest aufgerolltes, mit heißem Wasser gefülltes Handtuch, mit dem die Körperregion etwa 10 Minuten betupft wird.</p>"),
 ("Ergänzend", "Fango / Infrarot", "Wärme tanken und entspannen",
  "<p><b>Fango:</b> Wärmeplatten aus Heilerde, Moor und Paraffin halten über 20 Minuten die Wärme. Sie regen Durchblutung und Stoffwechsel an, entspannen die Muskulatur und lindern Schmerzen.</p><p><b>Infrarot:</b> Ein Strahler mit sechs Leuchten wärmt gezielt einzelne Körperstellen, auch im Sitzen. Die Wirkung ist sanfter und oberflächlicher als bei Fango.</p>"),
]
acc = "\n".join(
    f'<details data-cat="{c}"><summary>{n}<small>{s}</small></summary><div class="body">{b}</div></details>'
    for c, n, s, b in T)
V = [("p22", "Schulter kräftigen"), ("p17", "Übungen mit Kurzhantel"), ("p16", "Rücken mobilisieren"), ("p20", "Theraband-Training")]
vids = "".join(f'<div class="vid"><img src="img/{i}.jpg" alt="">{PLAY}<span>{t}</span></div>' for i, t in V)

page("physiotherapie.html", "Physiotherapie in Schorndorf – Physio-Aktiv",
     "Krankengymnastik, Manuelle Therapie, Lymphdrainage, Bobath, Sportphysiotherapie und mehr bei Physio-Aktiv in Schorndorf. Auf Rezept, privat und als Hausbesuch.",
     phead("p01", "Physiotherapeutin behandelt den Nacken einer Patientin", "Physiotherapie", "Physio-Aktiv",
           "Physiotherapie, auf Sie abgestimmt.",
           "Unsere Therapeuten sind auf viele Gebiete spezialisiert. Alle Behandlungen gibt es auf ärztliche Verordnung oder privat, für Patienten aus Schorndorf, Waiblingen und Umgebung.",
           '<div class="acts"><a class="btn acc" href="kontakt.html#termin">Termin anfragen</a></div>') + f"""
<section class="band">
  <div class="wrap split st">
    <div>
      <span class="kick">Unser Behandlungsangebot</span>
      <h2>17 Behandlungsformen</h2>
      <p class="lead">Klicken Sie eine Behandlung an, um mehr zu erfahren.</p>
      <div class="filters" role="group" aria-label="Behandlungen filtern" id="filters"></div>
      <div class="acc-list">
{acc}
      </div>
    </div>
    <div style="position:sticky;top:100px;display:grid;gap:16px">
      <div class="photo tall"><img src="img/p07.jpg" alt="Massage am Rücken"></div>
      <div class="card navy"><span class="k">Gut zu wissen</span><h3>Auf Rezept oder privat</h3><p>Alle Behandlungen sind auf ärztliche Verordnung und als Privatleistung möglich. Fragen beantworten wir Ihnen gern unter 07181 253232.</p></div>
    </div>
  </div>
</section>

<section class="band sky" id="hausbesuche">
  <div class="wrap">
    <div class="cards two" style="margin-top:0">
      <div class="card"><span class="k">Für Schulterpatienten</span><h3>Blankoverordnung</h3><p>Speziell bei Schultererkrankungen gibt es die Blankoverordnung. Unsere Physiotherapeuten entscheiden selbst, welche Maßnahmen nötig sind. Die Behandlung wird dadurch individueller und hochwertiger.</p></div>
      <div class="card"><span class="k">Wir kommen zu Ihnen</span><h3>Hausbesuche</h3><p>Ruben Schmid macht jeden Nachmittag Hausbesuche in Schorndorf und Umgebung, auch in Seniorenheimen. Möglich sind Krankengymnastik, Lymphdrainage und Massage.</p><p>Anfrage per E-Mail an ruben@schmid-schorndorf.de mit Telefonnummer und Foto oder Scan der Verordnung. Herr Schmid meldet sich innerhalb weniger Werktage.</p></div>
    </div>
  </div>
</section>

<section class="band" id="videos">
  <div class="wrap">
    <span class="kick">Neu: Übungsvideos</span>
    <h2>Ihre Übungen für zu Hause</h2>
    <p class="lead">Regelmäßige Hausaufgaben sind ein wichtiger Teil jeder Therapie. Unsere Therapeuten zeigen Ihnen die Übungen Schritt für Schritt im Video.</p>
    <div class="vids">{vids}</div>
  </div>
</section>
""" + cta("Erleben Sie unser Physiotherapie-Angebot.", "Wir nehmen uns Zeit für Ihren Befund und Ihren Behandlungsplan."))

# ---------------------------------------------------------------- Rückentraining
page("rueckentraining.html", "DAVID Rückentraining in Schorndorf – Physio-Aktiv",
     "DAVID Health Rückentraining bei Physio-Aktiv Schorndorf: computergestützte Kraftanalyse, fünf Geräte, Betreuung durch Physiotherapeuten. Über 10 Jahre FPZ-Erfahrung.",
     phead("p35", "Training am DAVID-Rückengerät", "DAVID Rückentraining", "FPZ-Erfahrung trifft DAVID Health",
           "Für einen starken Rücken und mehr Lebensqualität.",
           "Wissenschaftlich fundiertes Rückentraining mit messbaren Fortschritten und persönlicher Betreuung. Ein international erfolgreiches Konzept, das in vielen Kliniken und Gesundheitszentren eingesetzt wird.",
           '<div class="acts"><a class="btn acc" href="kontakt.html#termin">Beratungstermin vereinbaren</a></div>') + """
<section class="band">
  <div class="wrap split">
    <div>
      <span class="kick">Für wen?</span>
      <h2>Wiederkehrende Rückenschmerzen? Oder einfach vorbeugen?</h2>
      <p class="lead">Sie möchten wieder beweglicher, belastbarer und aktiver werden oder Ihren Rücken stärken, bevor Beschwerden entstehen? Dann ist unser DAVID Health Rückentraining das Richtige.</p>
      <p class="mute">Seit über 10 Jahren arbeiten wir mit dem FPZ-Rückenkonzept. Diese Erfahrung verbinden wir heute mit DAVID-Trainingstechnologie, computergestützter Kraftanalyse und der Betreuung durch speziell ausgebildete Physiotherapeuten.</p>
    </div>
    <div class="photo"><img src="img/p04.jpg" alt="Therapeutin begleitet das Training am DAVID-Gerät"></div>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <span class="kick">Gezieltes Training statt allgemeiner Rückenübungen</span>
    <h2>Fünf Geräte, fünf Bewegungsfunktionen.</h2>
    <p class="lead">Die Geräte passen die Belastung präzise an Ihre Voraussetzungen an. So können auch Menschen mit eingeschränkter Belastbarkeit kontrolliert trainieren, sofern keine medizinischen Gründe dagegensprechen.</p>
    <div class="moves">
      <div><b>Streckung</b><span>Kräftigung der aufrichtenden Rückenmuskulatur</span></div>
      <div><b>Beugung</b><span>Training der Muskulatur für die Rumpfbeugung</span></div>
      <div><b>Rotation</b><span>Kontrollierte Rumpfdrehung nach rechts und links</span></div>
      <div><b>Seitneigung</b><span>Seitliche Rumpfmuskulatur in beide Richtungen</span></div>
      <div><b>Halswirbelsäule</b><span>Hals und Nacken: Beugung, Streckung, Seitneigung</span></div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap split st">
    <div>
      <span class="kick">Erst messen. Dann trainieren. Fortschritte sehen.</span>
      <h2>So läuft Ihr Training ab</h2>
      <ol class="steps">
        <li><span class="n">1</span><div><h3>Computergestützte Kraftanalyse</h3><p>Mit der DAVID EVE Software messen wir die Kraft Ihrer Wirbelsäulenmuskulatur und vergleichen sie mit Referenzwerten gesunder Personen. Wir erklären Ihnen verständlich, wo Trainingsbedarf besteht.</p></div></li>
        <li><span class="n">2</span><div><h3>Individuelles Trainingsprogramm</h3><p>Auf Basis der Analyse, Ihrer Beschwerden und Ziele. Die Belastung wird kontrolliert gesteigert und regelmäßig angepasst.</p></div></li>
        <li><span class="n">3</span><div><h3>Persönliche Betreuung</h3><p>Sie trainieren nie allein. Speziell ausgebildete Physiotherapeuten achten auf die richtige Ausführung und passen die Belastung an.</p></div></li>
        <li><span class="n">4</span><div><h3>Regelmäßige Kraftmessungen</h3><p>Nach einigen Wochen und am Ende messen wir erneut. Grafiken zeigen Ihnen genau, wie sich Ihre Kraft entwickelt hat.</p></div></li>
      </ol>
    </div>
    <div style="display:grid;gap:16px">
      <div class="photo"><img src="img/p36.jpg" alt="Physiotherapeutin begleitet eine Patientin am Gerät"></div>
      <div class="card"><span class="k">Mehr als Gerätetraining</span><h3>Ganzheitlich für Ihren Rücken</h3><p>Ergänzend: Dehnungs- und Mobilisationsübungen, Koordinations- und Stabilisationsübungen sowie Kräftigung weiterer Muskelgruppen.</p></div>
      <div class="card navy"><span class="k">Warum drei Monate?</span><h3>Muskelaufbau braucht Zeit</h3><p>Muskeln passen sich nur an, wenn sie regelmäßig belastet werden. Deshalb empfehlen wir für den Einstieg etwa drei Monate, mit wiederholten Messungen.</p></div>
    </div>
  </div>
</section>

<section class="band sky">
  <div class="wrap">
    <span class="kick">Geeignet für</span>
    <h2>Für wen ist das Rückentraining?</h2>
    <div class="cards" style="grid-template-columns:repeat(4,minmax(0,1fr))">
      <div class="card"><h3>Chronische Rückenbeschwerden</h3><p>Gezieltes Krafttraining kann helfen, Beschwerden entgegenzuwirken.</p></div>
      <div class="card"><h3>Vorbeugung</h3><p>Eine starke Rumpfmuskulatur hilft im Alltag, im Beruf und beim Sport.</p></div>
      <div class="card"><h3>Viel Sitzen</h3><p>Ein aktiver Ausgleich zum Büroalltag.</p></div>
      <div class="card"><h3>Ehemalige FPZ-Teilnehmer</h3><p>Trainieren Sie bei uns weiter, unabhängig vom bisherigen FPZ-Lizenzkonzept.</p></div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <span class="kick">Ihre Teilnahmemöglichkeiten</span>
    <h2>So können Sie teilnehmen</h2>
    <div class="cards">
      <div class="card"><span class="k">Privatpatienten</span><h3>Mit KGG-Verordnung</h3><p>Mit ärztlicher Verordnung für Krankengymnastik am Gerät. Die Erstattung richtet sich nach Ihrem Tarif.</p></div>
      <div class="card"><span class="k">Gesetzlich Versicherte</span><h3>KGG-Rezept, dann weiter</h3><p>Start mit Verordnung. Nach den verordneten Einheiten können Sie als Selbstzahler weitertrainieren.</p></div>
      <div class="card"><span class="k">Selbstzahler</span><h3>10er-Karte oder Mitgliedschaft</h3><p>Die 10er-Karte für flexible Termine, die Mitgliedschaft für regelmäßiges Training.</p></div>
    </div>
    <h3 style="margin-top:40px">Ihre Vorteile auf einen Blick</h3>
    <ul class="checks two">
      <li>Über 10 Jahre Erfahrung mit dem FPZ-Rückenkonzept</li>
      <li>Wissenschaftlich fundiertes, individuell gesteuertes Training</li>
      <li>Fünf spezialisierte DAVID-Trainingsgeräte</li>
      <li>Kraftanalyse mit der DAVID EVE Software</li>
      <li>Vergleich mit Referenzwerten gesunder Personen</li>
      <li>Wiederholte Kraftmessungen zur Kontrolle</li>
      <li>Durchgehende Betreuung durch Physiotherapeuten</li>
      <li>Ergänzende Dehnungs-, Koordinations- und Kräftigungsübungen</li>
    </ul>
  </div>
</section>
""" + cta("Investieren Sie in Ihre Rückengesundheit.", "Wir informieren Sie gern über Ablauf, Teilnahme und Kosten.", btn="Beratung vereinbaren"))

# ---------------------------------------------------------------- Fitness
page("fitness.html", "Medizinisches Fitnesstraining Schorndorf – Fitness-Aktiv",
     "Fitness-Aktiv: medizinisches Fitnesstraining bei Physio-Aktiv Schorndorf. Individueller Trainingsplan, betreutes Zirkeltraining, kostenloses Probetraining.",
     phead("p23", "Trainingsfläche mit medizinischen Fitnessgeräten", "Fitness", "Fitness-Aktiv",
           "Ihr medizinisches Fitnessstudio in Schorndorf.",
           "Training unter Anleitung von medizinisch ausgebildetem Fachpersonal, kombinierbar mit individueller Physiotherapie.",
           '<div class="acts"><a class="btn acc" href="kontakt.html#termin">Kostenloses Probetraining</a></div>') + """
<section class="band">
  <div class="wrap split">
    <div class="mosaic">
      <img src="img/p14.jpg" alt="Trainer betreut ein Training an der Kabelzugstation">
      <img src="img/p15.jpg" alt="Einweisung an einem Trainingsgerät">
      <img src="img/p21.jpg" alt="Übung mit dem Theraband">
    </div>
    <div>
      <span class="kick">Ihre Ziele</span>
      <h2>Mehr Beweglichkeit, ein gesünderer Lebensstil.</h2>
      <p class="lead">Dank unserer medizinischen Trainingsgeräte ist das Training für jedes Alter und jedes Ziel geeignet.</p>
      <ul class="checks">
        <li>Neue Bewegungserfahrung und ein neues Körpergefühl</li>
        <li>Mehr Leistungsfähigkeit und bessere Ausdauer</li>
        <li>Ein gesundes Wohlfühlgewicht</li>
        <li>Stressabbau, besseres Herz-Kreislauf-System, bessere Koordination</li>
        <li>Osteoporosetraining und Aufrichtung der Haltung</li>
      </ul>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="wrap split st">
    <div>
      <span class="kick">Von Physiotherapeuten erstellt</span>
      <h2>Ihr persönlicher Trainingsplan</h2>
      <p class="lead">Alle unsere Physiotherapeuten haben viele Zusatzqualifikationen und jahrelange Erfahrung.</p>
      <ol class="steps">
        <li><span class="n">1</span><div><h3>Physiotherapeutischer Befund</h3><p>Wir schauen uns genau an, wo Sie stehen.</p></div></li>
        <li><span class="n">2</span><div><h3>Individueller Trainingsplan</h3><p>Abgestimmt auf Ihre Bedürfnisse und Ziele.</p></div></li>
        <li><span class="n">3</span><div><h3>Zwei Geräteeinweisungen</h3><p>Die zweite mit Kontrolle Ihrer Ausführung.</p></div></li>
        <li><span class="n">4</span><div><h3>Plan-Check alle 12 Wochen</h3><p>Und während des Trainings sind wir immer für Fragen da.</p></div></li>
      </ol>
    </div>
    <div>
      <div class="card" style="background:#ffffff12;border-color:#ffffff26;color:#fff"><span class="k">Cardiotraining</span><h3>Für Herz und Kreislauf</h3><p style="color:#c9d3ef">Stepper, Fahrräder, Laufbänder und Crosstrainer für ein abwechslungsreiches Ausdauertraining. Ziel: Herz-Kreislauf-Risiko senken, Stress abbauen, das Immunsystem stärken und Körperfett reduzieren.</p></div>
      <div class="card" style="background:#ffffff12;border-color:#ffffff26;color:#fff;margin-top:14px"><span class="k">Unverbindlich kennenlernen</span><h3>Kostenloser Infotermin</h3><p style="color:#c9d3ef">Wir zeigen Ihnen unsere Räume, beraten Sie und Sie können einige Geräte selbst ausprobieren.</p></div>
    </div>
  </div>
</section>

<section class="band" id="zirkel">
  <div class="wrap split">
    <div>
      <span class="kick">Fitness in der Gruppe</span>
      <h2>Betreutes Zirkeltraining: zeitsparend, individuell, effektiv.</h2>
      <p class="lead">Rund 35 Minuten reine Trainingszeit reichen für ein komplettes Ganzkörpertraining. Jeder trainiert mit seinem passenden Widerstand.</p>
      <p class="mute">Die Trainer sind gleichzeitig erfahrene Physiotherapeuten. Sie steuern Ihr Training über ein Trainingstagebuch, zeigen Alternativübungen bei Einschränkungen und wechseln regelmäßig die Trainingsmethode. Alle Geräte werden im Stehen benutzt, dadurch arbeiten Bauch, Rücken, Beine und Po die ganze Zeit mit.</p>
      <p class="facts">Auf <b>18 Stationen</b> trainieren Sie je <b>1 Minute</b>. Nach rund <b>35 Minuten</b> waren Bauch, Rücken, Beine und Po dran.</p>
      <ul class="checks two">
        <li>Für Jung und Alt</li><li>Beste Betreuung</li><li>Hohe Motivation in der Gruppe</li><li>Kraft und Ausdauer</li><li>Einfache Ausführung</li><li>Kostenlose Einführung + Probetraining</li>
      </ul>
    </div>
    <div class="photo tall"><img src="img/p11.jpg" alt="Trainer und Teilnehmer lachen am Trainingsgerät"></div>
  </div>
</section>
""" + cta("Lernen Sie uns unverbindlich kennen.", "Vereinbaren Sie Ihren kostenlosen Infotermin mit Probetraining.", btn="Probetraining vereinbaren"))

# ---------------------------------------------------------------- Kurse
page("kurse.html", "Kurse, Rehasport & T-RENA in Schorndorf – Physio-Aktiv",
     "Präventionskurse nach §20 mit Krankenkassenzuschuss, Rehasport Orthopädie, T-RENA, RV-Fit, Pilates, Yoga und Wirbelsäulengymnastik bei Physio-Aktiv Schorndorf.",
     phead("p03", "Gruppe beim Rehasport auf Matten", "Kurse & Reha", "Gesundheit und Wohlbefinden",
           "Kurse, Rehasport und Reha-Nachsorge.",
           "Alle Kurse werden von qualifizierten Therapeuten und Trainern betreut. Probestunden sind jederzeit möglich, den aktuellen Kursplan gibt es an der Rezeption.") + """
<section class="band">
  <div class="wrap">
    <span class="kick">Präventionskurse nach §20</span>
    <h2>Mit Zuschuss Ihrer Krankenkasse</h2>
    <p class="lead">Alle gesetzlichen Krankenkassen bezahlen ein- bis zweimal im Jahr Präventionskurse. Unsere Kurse sind von der Zentralen Prüfstelle Prävention zertifiziert. Ein Einstieg ist jederzeit möglich, fragen Sie den nächsten Kursstart unter 07181 253232 an.</p>
    <table class="stack">
      <thead><tr><th>Kurs</th><th>Inhalt</th><th>Umfang</th><th>Leitung</th><th>Preis</th></tr></thead>
      <tbody>
        <tr><td><b>Vitality</b><br><span class="badge">KU-BE-VRWYSD</span></td><td>Ganzkörperkräftigung an computergesteuerten Vitality-Care-Geräten von Ergo-Fit. Aufwärmen am Cardiogerät, Gerätetraining, Dehnung und Balance in kleiner Gruppe. Mit 60-minütiger Einweisung.</td><td>8 × 60 Min.</td><td>Jochen Pflaumer</td><td class="n">149 €</td></tr>
        <tr><td><b>ZirkelTrain</b><br><span class="badge">KU-BE-F2JU2H</span></td><td>Aufwärmen, rund 35 Minuten Zirkeltraining an Profigeräten, dazu Balance, TRX und Dehnübungen.</td><td>10 × 60 Min.</td><td>Jochen Pflaumer</td><td class="n">139 €</td></tr>
        <tr><td><b>RückenPOWER</b><br><span class="badge">KU-BE-JKZQ4N</span></td><td>Wirbelsäulengymnastik mit Bodenübungen zur Kräftigung, Balance und Dehnung für einen starken Rücken.</td><td>10 × 60 Min.</td><td>David Martinez</td><td class="n">139 €</td></tr>
      </tbody>
    </table>
    <div class="cards two">
      <div class="card"><span class="k">Online von zu Hause</span><h3>FPZ-Onlinekurse</h3><p>MultiFit (Ganzkörper mit Zehnkampf-Legende Jürgen Hingsen), KnochenFit (Osteoporose), BeckenBodenFit (Inkontinenz, z. B. nach Schwangerschaft oder Prostata-OP) und GelenkFit (Arthrose). Fast alle sind ZPP-zertifiziert.</p><p>Buchung über praevention.fpz.de. Mit dem Gutscheincode <span class="code">5V92QGM7</span> unterstützen Sie unser Zentrum.</p></div>
      <div class="card"><span class="k">Für Mitglieder inklusive</span><h3>Gymnastikkurse</h3><p><b>Wirbelsäulengymnastik:</b> Rückentraining mit Kräftigung und Dehnung. <b>Pilates:</b> ausgewogenes Ganzkörpertraining. <b>Yoga Mobility:</b> Beweglichkeit, Entspannung, Koordination und Kraft.</p><p>Nichtmitglieder können 10er-Karten kaufen.</p></div>
    </div>
  </div>
</section>

<section class="band dark" id="rehasport">
  <div class="wrap split">
    <div class="photo" style="box-shadow:20px 20px 0 var(--acc)"><img src="img/p16.jpg" alt="Physiotherapeut korrigiert eine Übung in der Gruppe"></div>
    <div>
      <span class="kick">Mit Reha-Aktiv e.V.</span>
      <h2>Rehasport Orthopädie</h2>
      <p class="lead">Physio-Aktiv und der Verein Reha-Aktiv e.V. bieten gemeinsam Rehasport an: Gymnastikkurse, die verschiedene Trainingsarten kombinieren, mehrmals pro Woche.</p>
      <p class="mute">Die Verordnung bekommen Sie bei Ihrem Arzt. Zu Beginn gibt es ein Beratungsgespräch, Termin unter 07181 253232. Für Rheuma-Funktionstraining verweisen wir auf die Rheuma-Liga.</p>
      <ul class="checks">
        <li>Mitgliedschaft während des Rehasports zu günstigen Konditionen</li>
        <li>Medizinisches Fitnesstraining wie in der besten Reha-Klinik</li>
        <li>Zirkeltraining, Wirbelsäulengymnastik und Pilates inklusive</li>
        <li>Parkkarte im Arnoldparkhaus: fast 50 % sparen</li>
        <li>Terminservice: Ihr fester Dauertermin wird eingerichtet</li>
      </ul>
    </div>
  </div>
</section>

<section class="band" id="trena">
  <div class="wrap split st">
    <div>
      <span class="kick">Seit 2019</span>
      <h2>T-RENA: Gerätetraining nach der Reha</h2>
      <p class="lead">Das Anschlusstraining der Deutschen Rentenversicherung nach Reha oder IRENA. Die Verordnung bekommen Sie direkt von Ihrer Reha-Klinik.</p>
      <ul class="checks">
        <li>Start innerhalb von 6 Wochen nach Ende der Reha</li>
        <li>Erster Termin: individuelle Trainingsplanung</li>
        <li>26 Einheiten innerhalb von 6 Monaten, 1–2 pro Woche</li>
        <li>Höchstens 6 Wochen Unterbrechung insgesamt</li>
        <li>Verlängerung um bis zu 26 Einheiten möglich</li>
        <li>5 € Fahrtkostenpauschale pro Termin von der DRV</li>
      </ul>
      <p class="mute">Bitte zu jedem Termin Sportkleidung, saubere Turnschuhe und ein Handtuch mitbringen. Begleitend sind weitere verordnete Heilmittel wie Krankengymnastik möglich.</p>
    </div>
    <div style="display:grid;gap:16px">
      <div class="photo"><img src="img/p14.jpg" alt="Training an der Kabelzugstation unter Anleitung"></div>
      <div class="card navy"><span class="k">Präventionsprogramm der Rentenversicherung</span><h3>RV-Fit</h3><p>Bei uns absolvieren Sie die wohnortnahe Trainingstherapie-Phase 2 und 3 Ihres RV-Fit-Programms. Mehr Infos unter rv-fit.de.</p></div>
    </div>
  </div>
</section>
""" + cta("Kurs gefunden?", "Fragen Sie den nächsten Kursstart an oder vereinbaren Sie eine Probestunde."))

# ---------------------------------------------------------------- Ernährung
page("ernaehrung.html", "Ernährung & HappyFigur – Physio-Aktiv Schorndorf",
     "HappyFigur 8-Wochen-Onlinekurs mit persönlichem Ernährungsplan, bis zu 100 % Krankenkassenzuschuss, plus kostenloser WhatsApp-Ernährungsservice.",
     phead("e1", "Zwei Personen mit Salatschüsseln", "Ernährung", "Ernährung",
           "Ernährung ist der Schlüssel zur Gesundheit.",
           "Ohne Verbote und ohne Verzicht: ein gesunder Mix auf dem Teller, der lange satt macht und Ihren Körper mit allen wichtigen Nährstoffen versorgt.") + """
<section class="band">
  <div class="wrap split">
    <div>
      <span class="kick">HappyFigur</span>
      <h2>Der 8-Wochen-Onlinekurs für Stoffwechsel, Figur und Wohlbefinden.</h2>
      <p class="lead">Gesund abnehmen, ohne strenge Diät und ohne Chaos in der Küche. Sie nehmen mit Ihren Lieblingsrezepten ab, weil alles auf Sie zugeschnitten ist.</p>
      <div class="price"><b>179 €</b><span>einmalig, von allen gesetzlichen Kassen bezuschusst, oft bis zu 100 %</span></div>
      <ul class="checks">
        <li>8 Wochen Online-Coaching mit leicht verständlichen Modulen</li>
        <li>Persönlicher Ernährungsplan nach Vorlieben, Allergien, Alltag und Kochzeit, digital nach 48 Stunden, gedruckt nach 7–10 Werktagen</li>
        <li>Jedes Rezept abgestimmt auf Ihr Gewicht und Ihr Ziel</li>
        <li>Inklusive Säure-Basen-Test</li>
        <li>Betreuung durch Diplom-Ökotrophologinnen per E-Mail und WhatsApp</li>
        <li>Inklusive 8 Wochen gratis Training bei uns</li>
      </ul>
      <a class="btn acc" href="kontakt.html#termin">Jetzt informieren</a>
    </div>
    <div class="photo"><img src="img/p06.jpg" alt="Ernährungsplan auf Tablet, Smartphone und als gedrucktes Heft"></div>
  </div>
</section>

<section class="band sky">
  <div class="wrap split">
    <div class="photo"><img src="img/p13.jpg" alt="Person misst ihren Bauchumfang"></div>
    <div>
      <span class="kick">Kostenlos</span>
      <h2>WhatsApp-Ernährungsservice</h2>
      <p class="lead">Fragen zu Ernährung, Abnehmen, Wechseljahren, Fitness oder Alltag? Unser Team aus studierten Ernährungsberaterinnen und Diplom-Ökotrophologinnen antwortet innerhalb von 24 Stunden, persönlich und individuell.</p>
      <p class="mute">Dazu bekommen Sie jede Woche ein neues Rezept und praktische Tipps für einen gesunden Alltag.</p>
      <div class="cards two">
        <div class="card"><h3>Rezeptwelt</h3><p>Gerichte, die den Stoffwechsel in Schwung bringen.</p></div>
        <div class="card"><h3>Eiweißrechner</h3><p>Finden Sie heraus, wie viel Eiweiß Sie täglich brauchen.</p></div>
      </div>
    </div>
  </div>
</section>
""" + cta("Ernährung und Training verbinden?", "Wir beraten Sie gern persönlich in der Praxis."))

# ---------------------------------------------------------------- Team
TEAM = [("Jochen Pflaumer", "Praxisinhaber, Physiotherapeut, Heilpraktiker der Physiotherapie, FPZ Hüft-Knietherapeut", "Leitung,Therapie"),
        ("Sabina Dorbert-Pflaumer", "Praxismanagerin", "Leitung"),
        ("Michael Ulmer", "Physiotherapeut, APM-Therapeut", "Therapie"),
        ("Lisa Hogh", "Physiotherapeutin, Sportlehrerin, FPZ Rückenschmerztherapeutin", "Therapie"),
        ("Kristin Schubert", "Physiotherapeutin, Sportlehrerin", "Therapie"),
        ("Regina Weik", "Physiotherapeutin", "Therapie"),
        ("Ruben Schmid", "Physiotherapeut, Hausbesuche", "Therapie"),
        ("David Martinez", "Physiotherapeut, FPZ Rückenschmerztherapeut, lizenzierter Fitnesstrainer", "Therapie,Training"),
        ("Ana Marques", "Physiotherapeutin", "Therapie"),
        ("Xhiliola Velika", "Physiotherapeutin, M. Sc. Physiotherapie, FPZ Rückenschmerztherapeutin", "Therapie"),
        ("Jörg Durian", "Masseur, Lymphdrainagetherapeut, Übungsleiter Rehasport Orthopädie", "Therapie,Training"),
        ("Alexander Westermeier", "Übungsleiter Rehasport Orthopädie, Fitnesstrainer, Fitnesskaufmann", "Training"),
        ("Amy Sieber", "Physiotherapeutin", "Therapie"),
        ("Sabine Melkun", "Übungsleiterin Rehasport Orthopädie, Kursleiterin", "Training"),
        ("Olga Blankenhagen", "Rezeption und Verwaltung", "Rezeption"),
        ("Silvia Jesse", "Rezeption", "Rezeption"),
        ("I. D.", "Physiotherapeut", "Therapie"),
        ("Alexandra Schimmel", "Rezeption und Verwaltung, Fitnesskauffrau, Übungsleiterin und Trainerin", "Rezeption,Training"),
        ("Xenia Westermeier", "Rezeption und Verwaltung, Übungsleiterin Rehasport, Fitnesstrainerin, Kursleiterin", "Rezeption,Training"),
        ("Muriel Birnbaum", "Rezeption und Verwaltung, Physiotherapeutin", "Rezeption,Therapie")]


def ini(n):
    if "." in n:
        return n.replace(" ", "")
    return "".join(w[0] for w in n.replace("-", " ").split()[:2])


names = "".join(f'<div data-g="{g}"><i>{ini(n)}</i><span><b>{n}</b><span>{r}</span></span></div>' for n, r, g in TEAM)
page("team.html", "Unser Team – Physio-Aktiv Schorndorf",
     "Das Team von Physio-Aktiv Schorndorf: Physiotherapeuten, Trainer, Übungsleiter und Rezeption.",
     phead("p12", "Lachender Therapeut im Trainingsbereich", "Team", "Das sind wir",
           "20 Menschen, die Sie bewegen.",
           "Physiotherapeuten mit vielen Zusatzqualifikationen, Trainer, Übungsleiter für Rehasport und ein Rezeptionsteam, das Ihnen Termine, Telefon und Verordnungen abnimmt.") + f"""
<section class="band">
  <div class="wrap">
    {REEL}
    <div class="groups" id="teamGroups" role="group" aria-label="Team filtern"></div>
    <div class="names">{names}</div>
  </div>
</section>
""" + cta("Wir freuen uns auf Sie.", "Lernen Sie uns persönlich kennen."))

# ---------------------------------------------------------------- Karriere
page("karriere.html", "Karriere – Physiotherapeut (m/w/d) in Schorndorf gesucht",
     "Physio-Aktiv Schorndorf sucht Physiotherapeuten (m/w/d) in Voll- oder Teilzeit. Unbefristet, flexible Arbeitszeiten, 4-Tage-Woche möglich.",
     phead("p18", "Zwei Kollegen begrüßen sich per Handschlag", "Karriere", "Karriere",
           "Verstärke unser Team in Schorndorf.",
           "Wir suchen ab sofort einen Physiotherapeuten (m/w/d) in Voll- oder Teilzeit. Deine Aufgaben passen wir an deine Interessen und Qualifikationen an.",
           '<div class="acts"><a class="btn acc" href="mailto:info@p-aktiv.de">Jetzt bewerben</a></div>') + """
<section class="band">
  <div class="wrap split">
    <div>
      <span class="kick">Wer wir sind</span>
      <h2>Ein familiäres Team mit Platz zum Wachsen.</h2>
      <p class="lead">Aktuell arbeiten bei uns 7 Physiotherapeuten, ein Masseur, 4 Rezeptionsfachkräfte und weitere Teilzeitkräfte. Weil wir unser Angebot ausbauen, suchen wir Verstärkung.</p>
      <p class="mute">Du arbeitest weitgehend eigenverantwortlich und kannst dich ganz auf deine Patienten konzentrieren. Termine, Telefon und Zusatzverordnungen übernimmt unsere Rezeption.</p>
    </div>
    <div class="photo"><img src="img/p20.jpg" alt="Übung mit dem Theraband unter Anleitung"></div>
  </div>
</section>

<section class="band sky">
  <div class="wrap">
    <span class="kick">Was dich erwartet</span>
    <h2>Deine Vorteile bei Physio-Aktiv</h2>
    <div class="cards">
      <div class="card"><span class="k">Sicherheit</span><h3>Krisensicher und familiär</h3><p>Wir unterstützen uns gegenseitig, mit guter Work-Life-Balance und angenehmem Arbeitsumfeld.</p></div>
      <div class="card"><span class="k">Abwechslung</span><h3>Breites Behandlungsspektrum</h3><p>Manuelle Therapie, Lymphdrainage, Bobath und mehr, Schwerpunkt Orthopädie und Neurologie, dazu MTT und Zirkeltraining.</p></div>
      <div class="card"><span class="k">Gehalt</span><h3>Sehr gute Vergütung</h3><p>Unbefristeter Vertrag, netto-optimiertes Gehalt, betriebliche Altersvorsorge, Fahrt- und Fortbildungszuschüsse.</p></div>
      <div class="card"><span class="k">Freizeit</span><h3>Flexibel arbeiten</h3><p>Überdurchschnittlich viele Urlaubstage, zwei Zusatztage für besondere Anlässe, Option auf eine 4-Tage-Woche.</p></div>
      <div class="card"><span class="k">Organisation</span><h3>Du behandelst, wir organisieren</h3><p>Die Rezeption kümmert sich um Terminvergabe, Telefon und physikalische Zusatzverordnungen.</p></div>
      <div class="card"><span class="k">Lage</span><h3>Zentral in Schorndorf</h3><p>Großer Pausenraum mit Küche, Umkleide, Restaurants und Cafés in der Nähe, Parkhaus direkt gegenüber.</p></div>
    </div>
  </div>
</section>
""" + cta("Interesse?", "Schick uns deine Bewerbung an info@p-aktiv.de oder ruf uns an.", btn="Kontakt aufnehmen"))

# ---------------------------------------------------------------- Kontakt
page("kontakt.html", "Kontakt & Anfahrt – Physio-Aktiv Schorndorf",
     "Physio-Aktiv, Arnoldstr. 5, 73614 Schorndorf. Telefon 07181 253232, info@p-aktiv.de. Öffnungszeiten und Terminanfrage.",
     """<section class="band contact" style="padding-top:clamp(48px,6vw,90px)">
  <div class="wrap cgrid">
    <div>
      <div class="crumb"><a href="index.html">Start</a> / Kontakt</div>
      <span class="kick">Kontakt</span>
      <h1 style="font-size:clamp(36px,5vw,58px)">Wir freuen uns auf Sie.</h1>
      <div class="cl">
        <span>Arnoldstr. 5, 73614 Schorndorf</span>
        <a href="tel:+497181253232">07181 253232</a>
        <a href="mailto:info@p-aktiv.de">info@p-aktiv.de</a>
      </div>
      <h3 style="margin:26px 0 0">Öffnungszeiten Fitness + Therapie</h3>
      <table class="hours" aria-label="Öffnungszeiten"><tbody class="hoursBody"></tbody></table>
      <div class="acts" style="margin:0"><a class="btn ghost" href="https://www.google.com/maps/search/?api=1&query=Physio-Aktiv+Arnoldstr.+5+73614+Schorndorf">Route planen</a></div>
      <p style="color:#c9d3ef;margin-top:16px">Parken: Arnoldparkhaus direkt gegenüber. Mitglieder sparen mit der entwerteten Parkkarte fast 50 %.</p>
      <a class="rev" href="https://www.google.com/search?q=Physio-Aktiv+Schorndorf"><span class="st">★★★★★</span><span>Zufrieden? Bewerten Sie uns bei Google.</span></a>
      <div class="sister">
        <b>Unsere zweite Praxis: Physiocare-Pflaumer</b>
        <p>Heinrich-Talmon-Groß-Straße 46, Schorndorf · 07181 2627422 · Praxis@Physiocare-Pflaumer.de · <a href="https://physiocare-pflaumer.de">physiocare-pflaumer.de</a></p>
      </div>
    </div>
    <form id="termin" novalidate>
      <h2 style="margin:0;font-size:28px">Termin anfragen</h2>
      <div class="row2">
        <label>Name<input id="fName" autocomplete="name" required></label>
        <label>Telefon<input id="fTel" type="tel" autocomplete="tel" required></label>
      </div>
      <label>E-Mail (optional)<input id="fMail" type="email" autocomplete="email"></label>
      <label>Worum geht es?
        <select id="fArt"><option>Physiotherapie mit Rezept</option><option>Physiotherapie privat</option><option>DAVID Rückentraining</option><option>Probetraining Fitness</option><option>Präventionskurs</option><option>Rehasport</option><option>T-RENA / RV-Fit</option><option>Hausbesuch</option><option>HappyFigur Ernährung</option><option>Sonstiges</option></select>
      </label>
      <label>Nachricht (optional)<textarea id="fMsg" placeholder="z. B. Wunschzeiten oder Beschwerden"></textarea></label>
      <button class="btn acc" type="submit">Anfrage senden</button>
      <div class="ok" id="ok" role="status">Danke! Wir melden uns so schnell wie möglich. In der Demo wird noch nichts verschickt.</div>
    </form>
  </div>
</section>
""")

# ---------------------------------------------------------------- Rechtliches
for fn, t in [("impressum.html", "Impressum"), ("datenschutz.html", "Datenschutzerklärung")]:
    page(fn, f"{t} – Physio-Aktiv Schorndorf", t, f"""<section class="band legal">
  <div class="wrap" style="max-width:820px">
    <div class="crumb" style="color:var(--mute)"><a href="index.html" style="color:var(--link)">Start</a> / {t}</div>
    <h1 style="font-size:clamp(34px,5vw,52px)">{t}</h1>
    <p class="note">Platzhalter in der Demo: Der rechtliche Text wird vor dem Livegang vollständig und geprüft eingefügt.</p>
    <h2>Angaben</h2>
    <p>Physio-Aktiv Physiotherapie · Fitness-Aktiv Medizinische Fitness · Reha-Aktiv e.V. Rehasportverein<br>Arnoldstr. 5, 73614 Schorndorf<br>Telefon 07181 253232 · info@p-aktiv.de<br>Geschäftsführer: Jochen Pflaumer</p>
  </div>
</section>
""")
print("ok")
