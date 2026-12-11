# Psycho 2 · Entwicklungspsychologie · Einheit 1 (Einführung & Methoden · Gehirn, Lernen und Verhalten)
# Quelle: Markdown-Zusammenfassung der Vorlesungsfolien Einheit 1 (43 Folien) vom Nutzer, Chat 1.31 (11.12.2026).
# Regeln (Chat 1.31):
# - Abgefragt wird vor allem, was auf den Folien mit „(I)“ markiert ist; Folien ohne (I) (Methoden-Überblick, Erhebungsinstrumente,
#   Indikatoren, Forschung und Kindeswohl) nur als Karte mit Hinweis und wenigen Fragen.
# - Organisatorisches, Termine, Passwort, Forschungsfragen der Dozentin, Videos und Literaturliste nicht abgefragt.
# - Keine Dozentennamen: Studien der Dozentin ohne Namen („COCON-Studie, 2024“, „Freundschaftsprojekt, 2024“).
# - Zahlen aus Grafiken nur als Trend, nicht als Wert abgefragt.
# - KLÄRUNG OFFEN (Plastizität, Folie 37): Folie nennt die zweite Form „erfahrungsunabhängige Plastizität“ (individuelle Erfahrungen),
#   Fachliteratur „erfahrungsabhängig“. Nutzer: vorerst wie auf der Folie; er hat die Dozentin gefragt. Betroffen: Karte 'plast-formen',
#   pe1-mc-17, pe1-tf-23, pe1-tf-24, pe1-gap-08 (kw enthält „KLAERUNG“). Nach Klärung anpassen.
# MC im echten Klausurformat: genau 4 Optionen, 1–4 richtig, richtige mit „*“.

def C(key, src, q, a, kw=''):
    return dict(key=key, src=src, q=q, a=a, kw=kw)

def H(t):
    return '<p><i>Hinweis: ' + t + '</i></p>'

NOI = H('Diese Folie ist nicht mit (I) markiert.')
GR = 'Einheit 1 · Grundlagen'
LF = 'Einheit 1 · Leitfragen'
ME = 'Einheit 1 · Methoden'
GH = 'Einheit 1 · Gehirn'
PL = 'Einheit 1 · Plastizität'

CARDS = [
    # ---------------------------------------------------------- Grundlagen
    C('beitrag', GR, 'Welchen <b>Beitrag</b> kann entwicklungspsychologische Forschung leisten?',
      '<ul><li>Werden Kinder <b>über die Zeit hinweg</b> untersucht, können <b>Entwicklungspfade</b> identifiziert werden.</li><li>Dabei zeigen sich <b>günstige und ungünstige Faktoren</b> für die Entwicklung.</li><li>→ Grundlage für <b>Prävention und Intervention</b> oder <b>politische Entscheidungen</b>.</li></ul>',
      'Beitrag Entwicklungspsychologie Entwicklungspfade Prävention Intervention politische Entscheidungen'),
    C('kauai', GR, 'Was ist die <b>Kauai-Studie</b> (Werner et al., Start 1955) und was hat sie gezeigt?',
      '<ul><li><b>698 Kinder</b> auf Hawaii, über <b>30 Jahre</b> untersucht.</li><li>Datenquellen: Interviews mit Kindern, Eltern, Lehrpersonen; ärztliche Unterlagen; Polizeiakten.</li><li>Befund: <b>Qualität der häuslichen Umgebung</b> = zentraler Prädiktor der Kindesentwicklung.</li><li>Einige Kinder waren <b>resilient</b>: trotz widriger Umstände physisch und mental gesunde, sozial integrierte Erwachsene.</li></ul>',
      'Kauai Studie Werner Hawaii Resilienz resilient häusliche Umgebung Prädiktor Längsschnitt'),
    C('def-entw', GR, 'Wie wird <b>Entwicklung</b> definiert (Trautner, 1992; Lang, Martin & Pinquart, 2012)?',
      '<p><b>Trautner (1992):</b> „Entwicklung bezieht sich auf <b>relativ überdauernde intraindividuelle Veränderungen des Erlebens und Verhaltens</b> über die Zeit hinweg.“</p><p><b>Lang, Martin & Pinquart (2012):</b> „Unter psychischer Entwicklung des Individuums versteht man heute die <b>geordnete (regelhafte), gerichtete und längerfristige Veränderung des Erlebens und Verhaltens über die Lebensspanne</b>.“</p>',
      'Definition Entwicklung Trautner Lang Martin Pinquart intraindividuell überdauernd Erleben Verhalten Lebensspanne'),
    C('intra-inter', GR, 'Was bedeuten <b>intraindividuelle Veränderungen</b> und <b>interindividuelle Unterschiede</b>?',
      '<ul><li><b>Psychische Entwicklung</b> bezieht sich auf <b>Erleben und Verhalten</b>.</li><li><b>Intraindividuelle Veränderungen</b> = Veränderungen <b>innerhalb</b> einer Person.</li><li><b>Interindividuelle Unterschiede/Veränderungen</b> = Unterschiede <b>zwischen</b> Personen.</li></ul>',
      'intraindividuell interindividuell innerhalb zwischen Personen Unterschiede Veränderungen'),
    C('kernbegriffe', GR, 'Welche <b>Kernbegriffe / zentralen Themen</b> nennt Einheit 1 (Folie 41)?',
      '<ol><li>Definition Entwicklung</li><li>Kontinuität vs. Diskontinuität</li><li>Anlage vs. Umwelt</li><li>Querschnitts- vs. Längsschnitts-Designs / interindividuelle vs. intraindividuelle Unterschiede</li><li>Mittelwert & Varianz</li><li>Gehirnbereiche, Funktionen & Lernen</li><li>Zentrale Prozesse der Gehirnentwicklung & zeitversetzte Reifung</li><li>Plastizität & Lernen (Befunde zur Einschulung)</li></ol>',
      'Kernbegriffe zentrale Themen Einheit 1 Überblick Prüfungsfokus'),
    # ---------------------------------------------------------- Leitfragen
    C('leitfragen', LF, 'Wie lauten die <b>7 Leitfragen</b> der Entwicklungspsychologie?',
      '<ol><li><b>Anlage vs. Umwelt</b></li><li><b>Das aktive Kind</b> – wie formen Kinder ihre Entwicklung?</li><li><b>Kontinuität / Diskontinuität</b></li><li><b>Mechanismen</b> entwicklungsbedingter Veränderungen</li><li>Der <b>soziokulturelle Kontext</b></li><li><b>Interindividuelle Unterschiede</b> – warum sind Kinder verschieden?</li><li><b>Forschung und Kindeswohl</b> – wie kann Forschung das Kindeswohl fördern?</li></ol>',
      '7 Leitfragen sieben Entwicklungspsychologie Überblick'),
    C('anlage-umwelt', LF, 'Was meinen <b>Anlage</b> und <b>Umwelt</b>, und wie geht die Forschung vor?',
      '<ul><li><b>Anlage:</b> biologische Grundausstattung – <b>Gene</b> (enthalten die komplette Erbinformation).</li><li><b>Umwelt:</b> materielle und soziale Umgebung.</li></ul><p><b>Forschungsansatz:</b> Aufteilung der <b>Verhaltensvarianz</b> in Anteile, die durch Gene bzw. durch Umwelt vorhergesagt werden. Frage: Wie isoliert man Gen- oder Umwelteinfluss?</p>',
      'Anlage Umwelt Gene Erbinformation Verhaltensvarianz'),
    C('studientypen', LF, 'Welche <b>Studientypen</b> trennen Gen- und Umwelteinfluss?',
      '<table><tr><th>Studientyp</th><th>Vorgehen</th><th>Leitfrage</th></tr><tr><td><b>Deprivationsstudien</b></td><td>Reduktion der Umwelteinflüsse (vor allem Tierstudien)</td><td>Was ist angeboren / umweltunabhängig?</td></tr><tr><td><b>Zwillingsstudien</b></td><td>Geneinfluss schätzen durch Vergleich ein- vs. zweieiiger Zwillinge</td><td>Was ist bei eineiigen Zwillingen ähnlicher?</td></tr><tr><td><b>Adoptionsstudien</b></td><td>Trennung von Geneinfluss (biologische Eltern) und Umwelteinfluss (Adoptiveltern / deren Kinder)</td><td>Wem sind die Kinder ähnlich?</td></tr></table>',
      'Deprivationsstudien Zwillingsstudien Adoptionsstudien eineiig zweieiig Tierstudien'),
    C('anlagewirkung', LF, 'Welche <b>Anlage-Umwelt-Korrelationen</b> (Anlagewirkungen auf die Umwelt) unterscheidet die Verhaltensgenetik?',
      '<p><b>Umwelt und Gene interagieren!</b></p><ul><li><b>Aktiv:</b> Die Person <b>wählt</b> eine bevorzugte Umwelt aus, z. B. <b>Berufswahl</b>.</li><li><b>Passiv:</b> Genüberlappung mit den Eltern → Eltern schaffen durch ihre Präferenzen ein „passendes“ Umfeld, z. B. <b>Musikalität</b>.</li><li><b>Evoziert:</b> Ein Merkmal <b>ruft</b> typische Umweltreaktionen <b>hervor</b>, z. B. <b>Intelligenz</b>.</li></ul>',
      'aktive passive evozierte Anlagewirkung Anlage-Umwelt-Korrelation Verhaltensgenetik Berufswahl Musikalität Intelligenz'),
    C('epigenetik', LF, 'Was versteht man unter <b>Epigenetik</b>?',
      '<p>Unsere Umwelt / unsere Erlebnisse verändern unsere <b>Genomexpression</b> (Gene werden an- oder abgeschaltet).</p><p>→ Selbst <b>100 % gleiche Gene</b> bedeuten nicht zwingend die gleiche Verhaltenssteuerung durch die Gene.</p>',
      'Epigenetik Genomexpression Gene an abgeschaltet'),
    C('dunedin', LF, 'Was zeigt die <b>Dunedin Longitudinal Study</b> (Caspi et al., 2002)?',
      '<ul><li>Längsschnitt: <b>Sozialverhalten über die ersten 40 Lebensjahre</b>.</li><li>Das Enzym <b>MAOA</b> hilft beim Abbau von Neurotransmittern (die bei Stress ausgeschüttet werden).</li><li>Befund: <b>geringere MAOA-Aktivität + mehr traumatische Erlebnisse</b> (Misshandlung in der Kindheit) → <b>mehr antisoziales Verhalten</b>.</li><li>Interpretation: Traumatische Ereignisse haben Personen mit geringer MAOA-Aktivität aufgrund des <b>genetischen Polymorphismus</b> stärker mitgenommen.</li></ul><p>Grafik: Ohne Misshandlung kaum Unterschied; je schwerer die Misshandlung, desto steiler steigt antisoziales Verhalten bei <b>niedriger</b> MAOA-Aktivität → <b>Gen-Umwelt-Interaktion</b> (Linien kreuzen sich).</p>',
      'Dunedin Caspi MAOA Gen-Umwelt-Interaktion Misshandlung antisoziales Verhalten Polymorphismus Neurotransmitter'),
    C('aktives-kind', LF, 'Was besagt die Leitfrage <b>„Das aktive Kind“</b>?',
      '<p><b>Annahme:</b> Kinder tragen zu ihrer eigenen Entwicklung bei.</p><p>Beispiel: Neugeborene werden von <b>Gesichtern</b> angezogen → stärkt die <b>Bindung</b> zu den Bezugspersonen.</p>',
      'aktives Kind Neugeborene Gesichter Bindung eigene Entwicklung'),
    C('kontinuitaet', LF, 'Was unterscheidet <b>kontinuierliche</b> und <b>diskontinuierliche</b> Entwicklung?',
      '<ul><li><b>Kontinuierlich:</b> kleine, gleichmäßige Schritte – <b>quantitativ</b>. Bild: Baum, der stetig wächst (glatte Kurve).</li><li><b>Diskontinuierlich:</b> größere, altersabhängige <b>Stufen</b> – <b>qualitativ</b>. Bild: Raupe → Puppe → Marienkäfer (Treppenkurve).</li></ul><p>Bekannte <b>Stufentheorien:</b> Piaget, Kohlberg, Erikson.</p>',
      'Kontinuität Diskontinuität kontinuierlich diskontinuierlich quantitativ qualitativ Stufen Stufentheorien Piaget Kohlberg Erikson'),
    C('mechanismen', LF, 'Durch welche <b>Mechanismen</b> kommt es zu entwicklungsbedingten Veränderungen?',
      '<p><b>Zusammenspiel von Genen, Gehirnstrukturen/-prozessen und Erfahrungen</b> des Kindes.</p><ul><li><b>Reifung:</b> genetisch gesteuerte Ausbildung physiologischer, motorischer oder psychischer Strukturen – Erfahrung ist <b>nicht</b> der kritische Aspekt.</li><li><b>Lernen:</b> relativ überdauernde Verhaltensänderung aufgrund von <b>Erfahrung und Übung</b>.</li><li><b>Sozialisation:</b> Lernvorgänge, die das Individuum zum <b>Mitglied einer Gesellschaft</b> werden lassen (Rolle des Individuums vs. des Kontextes, Zusammenwirken).</li></ul><p><b>Stern (1914), „Allgemeines Entwicklungstheorem“:</b> Entwicklung als <b>Zusammenwirken von Anlage, Umwelt und aktivem Individuum</b>.</p>',
      'Mechanismen Reifung Lernen Sozialisation Stern Entwicklungstheorem Anlage Umwelt aktives Individuum'),
    C('soziokultur', LF, 'Was ist der <b>soziokulturelle Kontext</b>?',
      '<ul><li>= <b>materielle, soziale, ökonomische und zeitgeschichtliche Umstände</b>.</li><li>Beispiele: Kinderbetreuung / Einschlafrituale (Tragetuch in den Anden vs. Kinderwagen).</li><li>Dimensionen z. B. historisch, ökonomisch, kulturell.</li><li><b>Kulturvergleiche:</b> Inwieweit werden Entwicklungen vom kulturellen Kontext beeinflusst – vs. inwieweit sind sie normativ/universell?</li></ul>',
      'soziokultureller Kontext materiell sozial ökonomisch zeitgeschichtlich Kulturvergleiche universell'),
    C('inter-faktoren', LF, 'Warum sind Kinder verschieden? Welche <b>Faktoren interindividueller Unterschiede</b> gibt es?',
      '<ul><li>genetische Unterschiede</li><li>unterschiedliche Behandlung durch Bezugspersonen</li><li>unterschiedliche Reaktionen bei gleichen Erfahrungen</li><li>Wahl unterschiedlicher Umgebungen</li></ul>',
      'interindividuelle Unterschiede Faktoren Kinder verschieden'),
    C('kindeswohl', LF, 'Wie kann <b>Forschung das Kindeswohl fördern</b>? (Beispiel Thinkerbell Labs)',
      '<p>Bericht für <b>Thinkerbell Labs</b> zur Bedeutung der Braille-Literalität für Kinder und Jugendliche mit Sehbeeinträchtigung. Empfehlungen:</p><ul><li><b>Kognitive Entwicklung/Intelligenz:</b> Vorsicht bei der Interpretation von Intelligenztestwerten (oft nur Teilbereiche).</li><li><b>Metakognition:</b> mehr metakognitive Fähigkeiten ins Curriculum, als Kennwert erfassen (zentral für selbstgesteuertes Lernen).</li><li><b>Sensorische Entwicklung:</b> erfassen, welchen primären Sinn ein Kind zum Lernen nutzt.</li><li><b>Sozio-emotionale Entwicklung:</b> Kommunikationsfähigkeiten ins Curriculum (z. B. kooperative Aktivitäten mit Peers), über Emotionen reflektieren, soziale Unterstützung durch Lehrpersonen & Eltern.</li></ul>' + NOI,
      'Forschung Kindeswohl Thinkerbell Braille Metakognition sensorisch sozio-emotional Empfehlungen'),
    # ---------------------------------------------------------- Methoden
    C('warum-methoden', ME, 'Warum sind <b>Forschungsmethoden</b> wichtig?',
      '<ul><li><b>Weiterentwicklung der Psychologie:</b> Theorien untersuchen → wissenschaftlicher Fortschritt; Daten gewinnen und auswerten → Transparenz.</li><li><b>Praktische Anwendungen:</b> Diagnostik (z. B. Entwicklungsstand, psychische Krankheiten), Technologien/Trainings entwickeln, Wirksamkeit prüfen.</li><li><b>Politische Implikationen:</b> z. B. Ausbildung von Lehrpersonen, KiTa-Plätze.</li></ul>' + NOI,
      'Methoden wichtig Fortschritt Transparenz Diagnostik politische Implikationen'),
    C('forschungszyklus', ME, 'Wie läuft ein <b>Forschungsprojekt</b> ab (Forschungszyklus)?',
      '<p><b>Problem (Forschungslücke) → Hypothese → Studiendesign → Methoden → Datenerhebung → Datenanalyse → Diskussion/Interpretation</b> → zurück zum Problem.</p><p>(in Anlehnung an Frankfort-Nachmias & Nachmias, 2015)</p>' + NOI,
      'Forschungszyklus Ablauf Forschungsprojekt Hypothese Studiendesign Datenerhebung Datenanalyse'),
    C('designs', ME, 'Welche <b>Forschungsdesigns</b> gibt es?',
      '<ul><li><b>Querschnittstudien:</b> z. B. verschiedene Altersgruppen zum <b>gleichen Zeitpunkt</b>.</li><li><b>Längsschnittstudien:</b> die <b>gleichen Kinder</b> werden mehrmals (z. B. alle 2 Jahre) befragt.</li><li><b>Sequentielle Designs:</b> Kombination von Quer- & Längsschnitt – verschiedene Altersgruppen werden mehrmals befragt.</li><li><b>Experimentalstudien:</b> Kinder in verschiedenen Bedingungen werden verglichen; <b>zufällige Zuteilung</b> kontrolliert für bestehende Unterschiede.</li><li><b>Evaluationsstudien:</b> die <b>Wirksamkeit einer Intervention</b> wird (meist experimentell) überprüft.</li></ul>',
      'Forschungsdesigns Querschnitt Längsschnitt sequentiell Experimentalstudie Evaluationsstudie'),
    C('quer-laengs', ME, 'Wie unterscheiden sich <b>Querschnitt-</b>, <b>Längsschnitt-</b> und <b>Kohortensequenzdesign</b>? (mit Beispiel)',
      '<ul><li><b>Querschnitt:</b> Kinder unterschiedlichen Alters zu <b>einem Messzeitpunkt</b> – z. B. 2017: 10-, 12- und 14-Jährige.</li><li><b>Längsschnitt:</b> <b>dieselben Kinder</b> zwei- oder mehrmals – z. B. 2017 (10 J.) → 2019 (12 J.) → 2021 (14 J.).</li><li><b>Kohortensequenzdesign:</b> Kombination – mehrere Geburtsjahrgänge werden jeweils mehrmals untersucht.</li></ul><table><tr><th>Jahrgang</th><th>2017</th><th>2019</th><th>2021</th></tr><tr><td>2011</td><td>–</td><td>–</td><td>10</td></tr><tr><td>2009</td><td>–</td><td>10</td><td>12</td></tr><tr><td>2007</td><td>10</td><td>12</td><td>14</td></tr><tr><td>2005</td><td>12</td><td>14</td><td>–</td></tr><tr><td>2003</td><td>14</td><td>–</td><td>–</td></tr></table>',
      'Querschnitt Längsschnitt Kohortensequenzdesign Kohorte Messzeitpunkt Geburtsjahrgang'),
    C('cocon', ME, 'Was ist die <b>COCON-Studie</b> (2024)?',
      '<p>Beispiel für ein <b>Kohorten-Sequenz-Design</b>.</p><ul><li><b>Multi-cohort study</b>, drei Kohorten (Start 2006): Kinder (6 J.), Jugendliche (15 J.), junge Erwachsene (21 J.).</li><li><b>Multi-informant study:</b> Zielperson, primäre Bezugsperson, Lehrperson.</li><li>Viele Erhebungswellen ab 2006 (bis 2021).</li></ul>',
      'COCON Kohorten-Sequenz-Design multi-cohort multi-informant Kohorten'),
    C('vor-nachteile', ME, 'Welche <b>Vor- und Nachteile</b> haben Querschnitt- und Längsschnittdesign? (Siegler et al., Tab. 1.5)',
      '<table><tr><th></th><th>Vorteile</th><th>Nachteile</th></tr><tr><td><b>Querschnitt</b></td><td>Nützliche Daten über <b>Unterschiede zwischen Altersgruppen</b>. <b>Schnell und leicht</b> durchzuführen.</td><td>Sagt nichts über die <b>Stabilität individueller Unterschiede</b> im Zeitverlauf und nichts über <b>Veränderungsmuster einzelner Kinder</b>.</td></tr><tr><td><b>Längsschnitt</b></td><td>Zeigt die <b>Stabilität individueller Unterschiede</b> über längere Zeit. Macht <b>langfristige Veränderungsmuster einzelner Kinder</b> sichtbar.</td><td>Teilnehmende können <b>verloren gehen (Drop-out)</b>. <b>Wiederholte Testung</b> kann die <b>externe Validität</b> beeinträchtigen.</td></tr></table>',
      'Vorteile Nachteile Querschnitt Längsschnitt Drop-out externe Validität Stabilität Veränderungsmuster'),
    C('beispielgrafiken', ME, 'Welche Fragen beantworten die <b>Beispielgrafiken</b> zu Quer- und Längsschnitt?',
      '<ul><li><b>Querschnitt</b> (moralische vs. konventionelle Begründungen für sozialen Ausschluss, 6, 9, 13 Jahre): <i>Welche Unterschiede gibt es zwischen Kindern unterschiedlichen Alters?</i> → Mit dem Alter <b>weniger moralische, mehr konventionelle</b> Begründungen; mit 13 etwa gleich häufig.</li><li><b>Längsschnitt</b> (fiktiv, Personen A und B mit 20–50 Jahren): <i>Wie gestalten sich Entwicklungsverläufe?</i> → zeigt <b>intraindividuelle Veränderungen</b>; A steigt, B sinkt, die Verläufe kreuzen sich.</li></ul>',
      'Beispielgrafik moralische konventionelle Begründungen sozialer Ausschluss Entwicklungsverläufe intraindividuell'),
    C('experiment', ME, 'Was unterscheidet <b>Experiment</b> und <b>Quasi-Experiment</b>? (mit Beispiel)',
      '<ul><li><b>Experiment:</b> Basiserhebung → <b>Randomisierung</b> → „Behandlung“ (Schulungsgruppe) vs. Kontrollgruppe → Nachuntersuchung → Vergleich.</li><li><b>Quasi-Experiment:</b> Basiserhebung → <b>keine Randomisierung</b> (bereits <b>bestehende Gruppen</b> werden Schulungs- bzw. Kontrollgruppe) → „Behandlung“ → Nachuntersuchung → Vergleich.</li></ul><p><b>Beispiel Quasi-Experiment: „Freundschaftsprojekt“</b> (Evaluationsstudie, 2024) – Können positive Beziehungen in der Klasse gefördert werden? Studierende im 3. Studienjahr, Primarschule (3.–6. Klasse). Interventionsgruppe: Vorlesung mit spezifischen Inhalten, Umsetzung 4 Wochen im Praktikum; Kontrollgruppe: reguläre Vorlesung und Praktikum. <b>Pre-Test → Post-Test</b>.</p>',
      'Experiment Quasi-Experiment Randomisierung Kontrollgruppe Freundschaftsprojekt Pre-Test Post-Test Evaluationsstudie'),
    C('indikatoren', ME, 'Welche <b>Indikatoren von Entwicklung</b> kann man messen (Beispiel Säugling vor Bechern)?',
      '<ul><li><b>Blickbewegungen:</b> wohin? wie lange? Pupillometrie</li><li><b>Gehirnaktivität:</b> Sauerstoffgehalt im Blut, elektrische Aktivität</li><li><b>Verhalten:</b> zeigen, greifen …</li><li><b>Gesichtszüge, Körperhaltung</b></li></ul>' + NOI,
      'Indikatoren Entwicklung Blickbewegungen Pupillometrie Gehirnaktivität Verhalten Körperhaltung'),
    C('instrumente', ME, 'Welche <b>Erhebungsinstrumente</b> gibt es? (Exkurs)',
      '<ul><li><b>Psychometrische Verfahren:</b> Fragebögen / Entwicklungstests mit Normen</li><li><b>Befragungen / Interviews:</b> (halb-)standardisiert oder offen; schriftlich oder mündlich; Fokusgruppen oder Interview; prospektiv oder retrospektiv</li><li><b>Selbstauskünfte:</b> z. B. Tagebuchstudien</li><li><b>Beobachtungen:</b> im Feld; strukturiert; teilnehmend – nicht teilnehmend; <b>Indikatoren müssen definiert werden</b> (z. B. für sichere Bindung)</li><li><b>Physiologische und neurowissenschaftliche Verfahren:</b> z. B. Herzrate, EEG, MRT oder fMRT</li><li><b>Soziale Netzwerkdaten oder GPS-Daten</b></li></ul><p>Beispiel Beobachtung durch Einwegspiegel: Marshmallow-Test (Belohnungsaufschub).</p>' + NOI,
      'Erhebungsinstrumente psychometrisch Fragebogen Interview Selbstauskunft Tagebuch Beobachtung EEG MRT fMRT GPS Marshmallow'),
    C('mittelwert-varianz', ME, 'Was beschreiben <b>Mittelwert</b> und <b>Varianz</b>?',
      '<ul><li><b>Mittelwert:</b> beschreibt <b>mittlere Verläufe</b>. Beispiel: mittlere Lesekompetenz von Frauen nach Altersgruppen – Höchstwert bei 25–29, danach Rückgang.</li><li><b>Varianz:</b> <b>Unterschiede zwischen Personen</b> – <i>das wollen wir erklären</i>. Beispiel: dieselben Daten als Boxplots – in jeder Altersgruppe große Streuung, die Verteilungen <b>überlappen stark</b> → Mittelwertsunterschiede sagen wenig über einzelne Personen aus.</li></ul>',
      'Mittelwert Varianz mittlere Verläufe Unterschiede zwischen Personen Boxplot Lesekompetenz Streuung'),
    # ---------------------------------------------------------- Gehirn
    C('einstiegsfragen', GH, 'Einstiegsfragen: Was stimmt? „Gehirnentwicklung ist vollständig genetisch vorprogrammiert.“ · „Manche Aspekte entwickeln sich noch bei jungen Erwachsenen.“ · „Lerntypen haben eine neurologische Grundlage.“',
      '<ul><li>Vollständig genetisch vorprogrammiert → <b>falsch</b> (Erfahrung/Plastizität spielen eine zentrale Rolle).</li><li>Manche Aspekte entwickeln sich noch bei jungen Erwachsenen → <b>richtig</b> (Frontalcortex, Myelinisierung).</li><li>Neurologische Grundlage für Lerntypen → <b>falsch</b> (komplexe Funktionen sind über verteilte Netzwerke organisiert).</li></ul>' + H('Die Auflösungen stehen nicht ausdrücklich auf den Folien, sie ergeben sich aus den folgenden Inhalten.'),
      'Einstiegsfragen Mentimeter genetisch vorprogrammiert junge Erwachsene Lerntypen Neuromythos'),
    C('cortex', GH, 'Wie ist der <b>cerebrale Cortex</b> aufgebaut?',
      '<p>Vier <b>Lappen</b> und <b>Assoziationsfelder</b>:</p><ul><li><b>Frontallappen</b> – präfrontaler Cortex, primärer motorischer Cortex</li><li><b>Parietallappen</b> – primärer somatosensorischer Cortex</li><li><b>Temporallappen</b> – primärer auditorischer Cortex</li><li><b>Okzipitallappen</b> – primärer visueller Cortex</li></ul><p>Außerdem primärer olfaktorischer Cortex. Jedes primäre sensorische Feld erhält Information von einem Sinnessystem; der primäre motorische Cortex steuert die Muskeln. <b>Assoziationsfelder</b> integrieren und verarbeiten den Input sensorischer und motorischer Felder.</p><p><b>Wichtig:</b> Komplexe geistige Funktionen werden von <b>mehreren Bereichen</b> vermittelt – je komplexer, desto mehr <b>verteilte Netzwerke</b>.</p>',
      'Cortex Großhirnrinde Lappen Frontallappen Parietallappen Temporallappen Okzipitallappen Assoziationsfelder motorisch somatosensorisch auditorisch visuell verteilte Netzwerke'),
    C('gehirn-begriffe', GH, 'Was sind <b>Neurone, Dendriten, Axone, Synapsen, Gliazellen</b>, graue und weiße Substanz?',
      '<ul><li><b>Neurone:</b> Nervenzellen</li><li><b>Dendriten:</b> Fasern, <b>erhalten</b> Signale von anderen Zellen</li><li><b>Axone:</b> Fasern, <b>übertragen</b> Signale an andere Neurone</li><li><b>Synapsen:</b> Verbindungsstellen zwischen sendendem und empfangendem Neuron</li><li><b>Gliazellen:</b> Stützfunktionen, z. B. Bildung der <b>Myelinscheide</b> → Signale besser und schneller übertragen → <b>wichtig für die Plastizität</b></li><li><b>Graue Substanz:</b> Zellkörper</li><li><b>Weiße Substanz:</b> Axone & Gliazellen</li></ul>',
      'Neurone Dendriten Axone Synapsen Gliazellen Myelinscheide graue Substanz weiße Substanz'),
    C('vier-mechanismen', GH, 'Welche <b>vier Mechanismen der Gehirnentwicklung</b> gibt es?',
      '<ol><li><b>Neurogenese:</b> vor allem <b>3./4. bis 18. Schwangerschaftswoche</b> – Vermehrung der Neurone durch Zellteilung (aber: lebenslang werden Neurone gebildet); danach <b>Migration & Ausdifferenzierung</b> (Dendritenbäume).</li><li><b>Synaptogenese:</b> Synapsenbildung (jedes Neuron mit Tausenden anderer); beginnt <b>vor der Geburt</b>, je nach Kortexregion <b>unterschiedliches Tempo</b> → hängt mit den Zeitpunkten zusammen, an denen Verhaltensweisen und Fertigkeiten ausgebildet werden.</li><li><b>Eliminierung von Synapsen (Pruning):</b> ca. <b>40 % überschüssige Synapsen</b> werden abgebaut.</li><li><b>Myelinisierung:</b> Isolation von Axonen zur effizienteren Reizleitung – <b>setzt sich bis ins junge Erwachsenenalter fort</b>.</li></ol>',
      'Neurogenese Synaptogenese Pruning Eliminierung Synapsen Myelinisierung Mechanismen Gehirnentwicklung Schwangerschaftswoche 40 Prozent'),
    C('synapsendichte', GH, 'Wie verläuft die <b>Synapsendichte</b> im visuellen und im präfrontalen Cortex?',
      '<ul><li><b>Visueller Cortex:</b> steiler Anstieg kurz nach der Geburt, Höchststand bereits im <b>ersten Lebensjahr</b>, danach Abnahme bis ca. 10 Jahre, dann stabil.</li><li><b>Präfrontaler Cortex:</b> langsamerer Anstieg, Höchststand erst um <b>ca. 4 Jahre</b>, danach langsamer Abbau mit deutlichem Rückgang in der <b>Adoleszenz</b>.</li></ul>',
      'Synapsendichte visueller Cortex präfrontaler Cortex Höchststand Abbau Adoleszenz'),
    C('zeitversetzt', GH, 'Was bedeutet <b>zeitversetzte Reifung funktioneller Netzwerke</b> (Casey et al., 2005)?',
      '<ul><li>Pränatal: <b>Neurulation</b>, dann <b>Zellproliferation und Migration</b>.</li><li>Ab kurz vor der Geburt: <b>Myelinisierung</b> (bis über 20 Jahre).</li><li>Erfahrungsabhängige Synapsenbildung und dendritische Verzweigung, dann Synaptogenese und <b>Pruning</b> – <b>zeitversetzt nach Region</b>:<ol><li><b>Sensomotorischer Cortex</b> – Höhepunkt am frühesten (erstes Lebensjahr)</li><li><b>Parietaler und temporaler Assoziationscortex</b> – später</li><li><b>Präfrontaler Cortex</b> – am spätesten (Höhepunkt ca. 2–4 Jahre, Abbau bis ca. 16 Jahre)</li></ol></li></ul>',
      'zeitversetzte Reifung funktionelle Netzwerke Casey Neurulation Proliferation Migration sensomotorisch Assoziationscortex präfrontal'),
    C('frontalcortex', GH, 'Warum gilt der <b>Frontalcortex</b> als „Exekutive“ des Gehirns, und wann entwickelt er sich?',
      '<p>Der Frontalcortex wird <b>als letztes entwickelt</b> und steuert:</p><ul><li>Aufmerksamkeit</li><li>Impulskontrolle</li><li>Vorhersagen von Konsequenzen</li><li>Prioritäten setzen</li></ul>',
      'Frontalcortex Exekutive Aufmerksamkeit Impulskontrolle Konsequenzen Prioritäten zuletzt entwickelt'),
    # ---------------------------------------------------------- Plastizität
    C('plastizitaet', PL, 'Was bedeuten <b>„Use it or lose it“</b> und <b>Plastizität</b>?',
      '<ul><li><b>„Use it or lose it“:</b> Synapsen, die <b>häufig aktiviert</b> werden, bleiben <b>selektiv erhalten</b>.</li><li><b>Plastizität:</b> <b>Grundlage des Lernens</b> – Veränderungsfähigkeit des Gehirns durch Erfahrung, insbesondere auch nach Schädigungen.<ul><li>→ Es muss <b>weniger Information in den Genen</b> enkodiert werden (die Gene reichen nur für einen Bruchteil der Ausstattung an Neuronen und Verbindungen).</li><li>→ Das Gehirn kann sich <b>besser von Verletzungen erholen</b>.</li></ul></li></ul>',
      'use it or lose it Plastizität Grundlage des Lernens Veränderungsfähigkeit Verletzungen Gene'),
    C('plast-formen', PL, 'Welche <b>zwei Formen der Plastizität</b> nennt die Folie?',
      '<ul><li><b>Erfahrungserwartende Plastizität:</b> Erfahrungen, die <b>jeder Mensch</b> macht (funktionierende sensomotorische Systeme, Stimulation von außen); das Gehirn <b>erwartet verlässlichen Input</b>. → Die Entwicklung von Hirnstrukturen <b>ist auf Erfahrung/Stimulation angewiesen</b>; es gibt <b>sensible Phasen</b>.</li><li><b>Erfahrungsunabhängige Plastizität</b> (Bezeichnung laut Folie): <b>individuelle Erfahrungen</b>, die zu Nervenverbindungen führen. → Zeigt sich in <b>strukturellen</b> (z. B. mehr Synapsen) <b>und funktionalen</b> Veränderungen (z. B. Hirnaktivität).</li></ul>'
      + H('In der Fachliteratur heißt die zweite Form <b>erfahrungsabhängige</b> Plastizität. Die Bezeichnung wird gerade mit der Dozentin geklärt; die App fragt vorerst wie auf der Folie ab.'),
      'erfahrungserwartende erfahrungsunabhängige erfahrungsabhängige Plastizität sensible Phasen individuelle Erfahrungen strukturell funktional KLAERUNG'),
    C('einschulung', PL, 'Was zeigt die Studie zu <b>Einschulung und exekutiven Funktionen</b> (McKay et al., 2022)?',
      '<p><b>Forschungslogik (Schulcutoff-Design, nach Morrison et al., 1997):</b> Kinder, die knapp vor bzw. nach dem Stichtag geboren sind, sind fast gleich alt, aber nur die einen werden eingeschult → <b>Alters- und Schuleffekte lassen sich trennen</b>.</p><ul><li>Zwei Erhebungswellen (Sommer 2018, 2019); 43 früh und 45 später eingeschulte Kinder.</li><li>Maße: <b>inhibitorische Kontrolle</b> (Go/NoGo-Aufgabe mit fNIRS), kognitive Flexibilität (Heart & Flower Task), Numeracy Screener, Wortschatz (Wechsler).</li><li>Befund Verhalten: Bei den <b>früh eingeschulten</b> Kindern stärkerer Anstieg der Inhibitionsleistung.</li><li>Hirnaktivierung im rechten und linken <b>frontalen</b> Cluster: eine Gruppe mit Zunahme, die andere mit Abnahme.</li><li>→ <b>Schulbesuch als Erfahrung</b> fördert die Entwicklung exekutiver Funktionen (<b>Plastizität</b>). Ähnliche Befunde für das <b>Arbeitsgedächtnis</b> (Davidson et al., 2023).</li></ul>',
      'Einschulung exekutive Funktionen McKay Schulcutoff Stichtag Morrison Go NoGo fNIRS Inhibition Schuleffekt Alterseffekt Arbeitsgedächtnis'),
]

ITEMS = []
def _src(t): return t
def mc(id, src, q, options, expl, kw):
    assert len(options) == 4, id
    corr = [i for i, o in enumerate(options) if o.startswith('*')]
    assert 1 <= len(corr) <= 4, id
    opts = [o[1:] if o.startswith('*') else o for o in options]
    ITEMS.append(dict(id=id, type='mc', q=q, options=opts, correct=corr[0] if len(corr) == 1 else corr, expl=expl, src=src, kw=kw))
def tf(id, src, statement, answer, expl, kw):
    ITEMS.append(dict(id=id, type='tf', statement=statement, answer=answer, expl=expl, src=src, kw=kw))
def gap(id, src, text, expl, kw):
    ITEMS.append(dict(id=id, type='gap', text=text, expl=expl, src=src, kw=kw))

# ---- Multiple Choice
mc('pe1-mc-01', GR, 'Was gehört zur <b>Definition von Entwicklung</b> nach Trautner (1992)?',
   ['*relativ überdauernde Veränderungen', '*intraindividuelle Veränderungen', '*Veränderungen des Erlebens und Verhaltens über die Zeit', 'kurzfristige Schwankungen zwischen verschiedenen Personen'],
   'Trautner: relativ überdauernde intraindividuelle Veränderungen des Erlebens und Verhaltens über die Zeit hinweg.', 'Definition Entwicklung Trautner')
mc('pe1-mc-02', GR, 'Welche Merkmale nennt die Definition von <b>Lang, Martin & Pinquart (2012)</b>?',
   ['*geordnet (regelhaft)', '*gerichtet', '*längerfristig, über die Lebensspanne', 'ausschließlich genetisch gesteuert'],
   'Geordnete (regelhafte), gerichtete und längerfristige Veränderung des Erlebens und Verhaltens über die Lebensspanne.', 'Definition Lang Martin Pinquart')
mc('pe1-mc-03', GR, 'Was zeigte die <b>Kauai-Studie</b>?',
   ['*Die Qualität der häuslichen Umgebung ist ein zentraler Prädiktor der Kindesentwicklung.', '*Einige Kinder entwickelten sich trotz widriger Umstände gesund und sozial integriert (Resilienz).', 'Die Gene allein sagen die Kindesentwicklung vorher.', 'Alle Kinder aus widrigen Umständen entwickelten sich ungünstig.'],
   '698 Kinder auf Hawaii, über 30 Jahre untersucht.', 'Kauai Resilienz')
mc('pe1-mc-04', LF, 'Welche gehören zu den <b>7 Leitfragen</b> der Entwicklungspsychologie?',
   ['*Anlage vs. Umwelt', '*Kontinuität / Diskontinuität', '*Der soziokulturelle Kontext', 'Bewusstes vs. unbewusstes Lernen'],
   'Außerdem: das aktive Kind, Mechanismen, interindividuelle Unterschiede, Forschung und Kindeswohl.', '7 Leitfragen')
mc('pe1-mc-05', LF, 'Welche Studie passt zu welcher <b>Leitfrage zur Trennung von Anlage und Umwelt</b>?',
   ['*Deprivationsstudie: Was ist angeboren / umweltunabhängig?', '*Zwillingsstudie: Was ist bei eineiigen Zwillingen ähnlicher?', '*Adoptionsstudie: Wem sind die Kinder ähnlich?', 'Deprivationsstudie: Wem sind die Kinder ähnlich?'],
   'Deprivationsstudien reduzieren Umwelteinflüsse (vor allem Tierstudien).', 'Deprivation Zwillinge Adoption')
mc('pe1-mc-06', LF, 'Welche Zuordnung von <b>Anlagewirkung</b> und Beispiel stimmt laut Folie?',
   ['*aktiv – Berufswahl', '*passiv – Musikalität', '*evoziert – Intelligenz', 'aktiv – Intelligenz'],
   'Aktiv: Person wählt Umwelt. Passiv: Eltern schaffen passendes Umfeld. Evoziert: Merkmal ruft Umweltreaktionen hervor.', 'Anlagewirkung Beispiele')
mc('pe1-mc-07', LF, 'Was beschreibt die <b>passive</b> Anlagewirkung auf die Umwelt?',
   ['*Durch Genüberlappung schaffen die Eltern mit ihren Präferenzen ein „passendes“ Umfeld für das Kind.', 'Die Person wählt selbst eine bevorzugte Umwelt aus.', 'Ein Merkmal ruft typische Reaktionen der Umwelt hervor.', 'Die Umwelt schaltet Gene an oder ab.'],
   'Gene an/ab = Epigenetik; Wahl = aktiv; hervorrufen = evoziert.', 'passive Anlagewirkung')
mc('pe1-mc-08', LF, 'Was zeigt die <b>Dunedin-Studie</b> (Caspi et al., 2002)?',
   ['*Geringe MAOA-Aktivität plus Misshandlung in der Kindheit geht mit mehr antisozialem Verhalten einher.', '*Es handelt sich um eine Gen-Umwelt-Interaktion.', '*MAOA hilft beim Abbau von Neurotransmittern, die bei Stress ausgeschüttet werden.', 'Ohne Misshandlung zeigen Personen mit geringer MAOA-Aktivität deutlich mehr antisoziales Verhalten.'],
   'Ohne Misshandlung gibt es kaum einen Unterschied; die Linien kreuzen sich.', 'Dunedin MAOA')
mc('pe1-mc-09', LF, 'Was gilt für <b>diskontinuierliche</b> Entwicklung?',
   ['*Sie verläuft in größeren, altersabhängigen Stufen.', '*Sie beschreibt qualitative Veränderungen.', '*Stufentheorien (Piaget, Kohlberg, Erikson) gehen davon aus.', 'Sie verläuft in kleinen, gleichmäßigen Schritten.'],
   'Kleine gleichmäßige Schritte = kontinuierlich (quantitativ), Bild: wachsender Baum.', 'diskontinuierlich Stufen')
mc('pe1-mc-10', LF, 'Welche Zuordnung der <b>Mechanismen entwicklungsbedingter Veränderung</b> stimmt?',
   ['*Reifung: genetisch gesteuerte Ausbildung von Strukturen, Erfahrung ist nicht der kritische Aspekt', '*Lernen: relativ überdauernde Verhaltensänderung durch Erfahrung und Übung', '*Sozialisation: Lernvorgänge, die zum Mitglied einer Gesellschaft machen', 'Reifung: Verhaltensänderung durch Übung'],
   'Stern (1914): Entwicklung als Zusammenwirken von Anlage, Umwelt und aktivem Individuum.', 'Reifung Lernen Sozialisation')
mc('pe1-mc-11', LF, 'Welche Faktoren erklären laut Folie <b>interindividuelle Unterschiede</b>?',
   ['*genetische Unterschiede', '*unterschiedliche Behandlung durch Bezugspersonen', '*unterschiedliche Reaktionen bei gleichen Erfahrungen', 'gleiche Wahl von Umgebungen'],
   'Vierter Faktor: Wahl unterschiedlicher Umgebungen.', 'interindividuelle Unterschiede Faktoren')
mc('pe1-mc-12', ME, 'Welche Aussagen zu <b>Forschungsdesigns</b> stimmen?',
   ['*Im Querschnitt werden verschiedene Altersgruppen zum gleichen Zeitpunkt untersucht.', '*Im Längsschnitt werden dieselben Kinder mehrmals untersucht.', '*Sequentielle Designs kombinieren Quer- und Längsschnitt.', 'In Experimentalstudien wählen die Kinder ihre Bedingung selbst.'],
   'Im Experiment kontrolliert die zufällige Zuteilung für bestehende Unterschiede.', 'Forschungsdesigns')
mc('pe1-mc-13', ME, 'Was sind <b>Nachteile des Längsschnittdesigns</b>?',
   ['*Teilnehmende können verloren gehen (Drop-out).', '*Wiederholte Testung kann die externe Validität beeinträchtigen.', 'Es sagt nichts über die Stabilität individueller Unterschiede.', 'Es sagt nichts über Veränderungsmuster einzelner Kinder.'],
   'Die beiden letzten Punkte sind Nachteile des Querschnittdesigns.', 'Nachteile Längsschnitt')
mc('pe1-mc-14', ME, 'Was sind <b>Vorteile des Querschnittdesigns</b>?',
   ['*nützliche Daten über Unterschiede zwischen Altersgruppen', '*schnell und leicht durchzuführen', 'zeigt die Stabilität individueller Unterschiede', 'macht langfristige Veränderungsmuster einzelner Kinder sichtbar'],
   'Stabilität und individuelle Veränderungsmuster zeigt das Längsschnittdesign.', 'Vorteile Querschnitt')
mc('pe1-mc-15', ME, 'Was unterscheidet ein <b>Quasi-Experiment</b> von einem Experiment?',
   ['*Es gibt keine Randomisierung.', '*Bereits bestehende Gruppen werden zur Schulungs- bzw. Kontrollgruppe.', 'Es gibt keine Kontrollgruppe.', 'Es gibt keine Nachuntersuchung.'],
   'Beispiel: Freundschaftsprojekt (Evaluationsstudie, 2024) mit Pre- und Post-Test.', 'Quasi-Experiment')
mc('pe1-mc-16', GH, 'Welche Zuordnung von <b>Lappen</b> und primärem Cortex stimmt?',
   ['*Frontallappen – primärer motorischer Cortex', '*Parietallappen – primärer somatosensorischer Cortex', '*Okzipitallappen – primärer visueller Cortex', 'Temporallappen – primärer visueller Cortex'],
   'Der Temporallappen enthält den primären auditorischen Cortex.', 'Lappen Cortex')
mc('pe1-mc-17', PL, 'Was gilt laut Folie für die <b>beiden Formen der Plastizität</b>?',
   ['*Erfahrungserwartende Plastizität: Erfahrungen, die jeder Mensch macht; es gibt sensible Phasen.', '*Erfahrungsunabhängige Plastizität (laut Folie): individuelle Erfahrungen, die zu Nervenverbindungen führen.', '*Die Veränderungen zeigen sich strukturell und funktional.', 'Die Entwicklung von Hirnstrukturen ist nicht auf Stimulation angewiesen.'],
   'Erfahrungserwartend: Die Entwicklung von Hirnstrukturen ist auf Erfahrung/Stimulation angewiesen. Bezeichnung „erfahrungsunabhängig“ wie auf der Folie – Klärung mit der Dozentin offen.', 'Plastizität Formen KLAERUNG')
mc('pe1-mc-18', GH, 'Welche Aussagen zu den <b>Mechanismen der Gehirnentwicklung</b> stimmen?',
   ['*Neurogenese findet vor allem in der 3./4. bis 18. Schwangerschaftswoche statt.', '*Die Synaptogenese beginnt vor der Geburt.', '*Beim Pruning werden ca. 40 % überschüssige Synapsen abgebaut.', 'Die Myelinisierung ist mit der Geburt abgeschlossen.'],
   'Die Myelinisierung setzt sich bis ins junge Erwachsenenalter fort.', 'Mechanismen Gehirnentwicklung')
mc('pe1-mc-19', GH, 'Was steuert der <b>Frontalcortex</b> als „Exekutive“ des Gehirns?',
   ['*Aufmerksamkeit', '*Impulskontrolle', '*Vorhersagen von Konsequenzen', 'Verarbeitung visueller Reize'],
   'Außerdem: Prioritäten setzen. Visuelle Reize: Okzipitallappen.', 'Frontalcortex Exekutive')
mc('pe1-mc-20', GH, 'In welcher <b>Reihenfolge</b> erreichen Synaptogenese und Pruning ihren Höhepunkt (Casey et al., 2005)?',
   ['*Sensomotorischer Cortex → parietaler/temporaler Assoziationscortex → präfrontaler Cortex', 'Präfrontaler Cortex → sensomotorischer Cortex → Assoziationscortex', 'Assoziationscortex → präfrontaler Cortex → sensomotorischer Cortex', 'Alle Regionen gleichzeitig'],
   'Zeitversetzte Reifung: der präfrontale Cortex am spätesten.', 'zeitversetzte Reifung Reihenfolge')
mc('pe1-mc-21', GH, 'Welche Zuordnung stimmt?',
   ['*Dendriten erhalten Signale von anderen Zellen.', '*Axone übertragen Signale an andere Neurone.', '*Weiße Substanz besteht aus Axonen und Gliazellen.', 'Graue Substanz besteht aus Myelinscheiden.'],
   'Graue Substanz = Zellkörper.', 'Neurone Dendriten Axone Substanz')
mc('pe1-mc-22', PL, 'Was bringt die <b>Plastizität</b> des Gehirns mit sich?',
   ['*Sie ist Grundlage des Lernens.', '*Es muss weniger Information in den Genen enkodiert werden.', '*Das Gehirn kann sich besser von Verletzungen erholen.', 'Häufig aktivierte Synapsen werden bevorzugt abgebaut.'],
   '„Use it or lose it“: häufig aktivierte Synapsen bleiben selektiv erhalten.', 'Plastizität Folgen')
mc('pe1-mc-23', PL, 'Was gilt für die Studie zu <b>Einschulung und exekutiven Funktionen</b> (McKay et al., 2022)?',
   ['*Durch den Stichtag lassen sich Alters- und Schuleffekte trennen.', '*Inhibitorische Kontrolle wurde mit einer Go/NoGo-Aufgabe erfasst.', '*Früh eingeschulte Kinder verbesserten ihre Inhibitionsleistung stärker.', 'Es zeigte sich kein Effekt des Schulbesuchs.'],
   'Schulbesuch als Erfahrung fördert die Entwicklung exekutiver Funktionen. Ähnlich für das Arbeitsgedächtnis.', 'Einschulung McKay')
mc('pe1-mc-24', ME, 'Was beschreiben <b>Mittelwert</b> und <b>Varianz</b>?',
   ['*Der Mittelwert beschreibt mittlere Verläufe.', '*Die Varianz beschreibt Unterschiede zwischen Personen.', '*Die Varianz ist das, was man erklären will.', 'Ein Mittelwertsunterschied zwischen Altersgruppen gilt für jede einzelne Person.'],
   'Die Verteilungen der Altersgruppen überlappen stark – Mittelwerte sagen wenig über Einzelne.', 'Mittelwert Varianz')

# ---- Richtig/Falsch
tf('pe1-tf-01', GR, 'Intraindividuelle Veränderungen sind Veränderungen innerhalb einer Person.', True, 'Interindividuell = zwischen Personen.', 'intraindividuell')
tf('pe1-tf-02', GR, 'Interindividuelle Unterschiede sind Unterschiede innerhalb einer Person über die Zeit.', False, 'Interindividuell = zwischen Personen; innerhalb einer Person = intraindividuell.', 'interindividuell')
tf('pe1-tf-03', GR, 'Psychische Entwicklung bezieht sich auf Erleben und Verhalten.', True, 'So steht es bei den Schlüsselbegriffen der Definition.', 'psychische Entwicklung')
tf('pe1-tf-04', GR, 'In der Kauai-Studie wurden rund 700 Kinder über 30 Jahre hinweg untersucht.', True, 'Genau 698 Kinder auf Hawaii, Start 1955.', 'Kauai')
tf('pe1-tf-05', GR, 'Resiliente Kinder entwickeln sich trotz widriger Umstände zu gesunden, sozial integrierten Erwachsenen.', True, 'Befund der Kauai-Studie.', 'Resilienz')
tf('pe1-tf-06', LF, 'Deprivationsstudien werden vor allem mit Tieren durchgeführt.', True, 'Sie reduzieren die Umwelteinflüsse.', 'Deprivation')
tf('pe1-tf-07', LF, 'Bei Adoptionsstudien vergleicht man eineiige mit zweieiigen Zwillingen.', False, 'Das sind Zwillingsstudien. Adoptionsstudien trennen biologische Eltern (Gene) und Adoptiveltern (Umwelt).', 'Adoption Zwillinge')
tf('pe1-tf-08', LF, 'Bei der evozierten Anlagewirkung wählt die Person selbst ihre bevorzugte Umwelt aus.', False, 'Das ist die aktive Anlagewirkung. Evoziert: ein Merkmal ruft typische Umweltreaktionen hervor.', 'evozierte aktive Anlagewirkung')
tf('pe1-tf-09', LF, 'Laut Epigenetik bedeuten 100 % gleiche Gene nicht zwingend die gleiche Verhaltenssteuerung.', True, 'Umwelt und Erlebnisse verändern die Genomexpression.', 'Epigenetik')
tf('pe1-tf-10', LF, 'Epigenetik bedeutet, dass die Gene die Umwelt verändern.', False, 'Umgekehrt: Umwelt und Erlebnisse verändern die Genomexpression (Gene an/aus).', 'Epigenetik')
tf('pe1-tf-11', LF, 'In der Dunedin-Studie zeigen Personen mit hoher MAOA-Aktivität nach Misshandlung das meiste antisoziale Verhalten.', False, 'Am meisten bei geringer MAOA-Aktivität und schwerer Misshandlung.', 'Dunedin MAOA')
tf('pe1-tf-12', LF, 'Die Leitfrage „Das aktive Kind“ nimmt an, dass Kinder zu ihrer eigenen Entwicklung beitragen.', True, 'Beispiel: Neugeborene werden von Gesichtern angezogen.', 'aktives Kind')
tf('pe1-tf-13', LF, 'Kontinuierliche Entwicklung beschreibt qualitative Veränderungen in Stufen.', False, 'Kontinuierlich = quantitativ, kleine gleichmäßige Schritte. Stufen = diskontinuierlich.', 'Kontinuität')
tf('pe1-tf-14', LF, 'Bei der Reifung ist Erfahrung nicht der kritische Aspekt.', True, 'Reifung = genetisch gesteuerte Ausbildung von Strukturen.', 'Reifung')
tf('pe1-tf-15', LF, 'Stern (1914) beschreibt Entwicklung als Zusammenwirken von Anlage, Umwelt und aktivem Individuum.', True, '„Allgemeines Entwicklungstheorem“.', 'Stern')
tf('pe1-tf-16', LF, 'Kulturvergleiche fragen, inwieweit Entwicklungen vom kulturellen Kontext beeinflusst oder universell sind.', True, 'Teil der Leitfrage soziokultureller Kontext.', 'Kulturvergleiche')
tf('pe1-tf-17', ME, 'Ein Kohortensequenzdesign untersucht mehrere Geburtsjahrgänge jeweils mehrmals.', True, 'Kombination aus Quer- und Längsschnitt, z. B. COCON-Studie.', 'Kohortensequenz')
tf('pe1-tf-18', ME, 'Bei einem Experiment kontrolliert die zufällige Zuteilung für bestehende Unterschiede.', True, 'Randomisierung.', 'Experiment Randomisierung')
tf('pe1-tf-19', ME, 'Das Freundschaftsprojekt war ein randomisiertes Experiment.', False, 'Es war ein Quasi-Experiment (Evaluationsstudie) ohne Randomisierung.', 'Freundschaftsprojekt Quasi-Experiment')
tf('pe1-tf-20', ME, 'Querschnittdesigns sagen etwas über die Stabilität individueller Unterschiede im Zeitverlauf.', False, 'Das leistet das Längsschnittdesign; der Querschnitt sagt darüber nichts.', 'Querschnitt Stabilität')
tf('pe1-tf-21', ME, 'Im Querschnitt-Beispiel nehmen moralische Begründungen für sozialen Ausschluss mit dem Alter ab.', True, 'Konventionelle nehmen zu; mit 13 Jahren etwa gleich häufig.', 'Beispielgrafik Querschnitt')
tf('pe1-tf-22', ME, 'Bei der Lesekompetenz überlappen die Verteilungen der Altersgruppen stark.', True, 'Darum sagen Mittelwertsunterschiede wenig über einzelne Personen aus.', 'Varianz Boxplot')
tf('pe1-tf-23', PL, 'Bei der erfahrungserwartenden Plastizität gibt es sensible Phasen.', True, 'Das Gehirn erwartet verlässlichen Input, den jeder Mensch bekommt.', 'erfahrungserwartend sensible Phasen KLAERUNG')
tf('pe1-tf-24', PL, 'Die erfahrungsunabhängige Plastizität (laut Folie) zeigt sich in strukturellen und funktionalen Veränderungen.', True, 'Z. B. mehr Synapsen bzw. veränderte Hirnaktivität. Bezeichnung wie auf der Folie – Klärung mit der Dozentin offen.', 'erfahrungsunabhängig strukturell funktional KLAERUNG')
tf('pe1-tf-25', GH, 'Im Laufe des Lebens werden keine neuen Neurone mehr gebildet.', False, 'Neurogenese vor allem pränatal, aber im gesamten Leben werden Neurone gebildet.', 'Neurogenese')
tf('pe1-tf-26', GH, 'Die Synaptogenese verläuft je nach Kortexregion in unterschiedlichem Tempo.', True, 'Das hängt mit den Zeitpunkten zusammen, an denen Fertigkeiten ausgebildet werden.', 'Synaptogenese Tempo')
tf('pe1-tf-27', GH, 'Die Synapsendichte im visuellen Cortex erreicht ihren Höchststand bereits im ersten Lebensjahr.', True, 'Im präfrontalen Cortex erst um ca. 4 Jahre.', 'Synapsendichte visuell')
tf('pe1-tf-28', GH, 'Gliazellen bilden die Myelinscheide und sind wichtig für die Plastizität des Gehirns.', True, 'Signale werden besser und schneller übertragen.', 'Gliazellen Myelinscheide')
tf('pe1-tf-29', GH, 'Komplexe geistige Funktionen sind jeweils in einem einzigen Hirnbereich lokalisiert.', False, 'Sie werden von mehreren Bereichen vermittelt; je komplexer, desto mehr verteilte Netzwerke.', 'verteilte Netzwerke')
tf('pe1-tf-30', GH, 'Bestimmte Aspekte des Gehirns entwickeln sich noch bei jungen Erwachsenen.', True, 'Z. B. Frontalcortex und Myelinisierung.', 'junge Erwachsene Myelinisierung')
tf('pe1-tf-31', PL, '„Use it or lose it“ heißt: Häufig aktivierte Synapsen bleiben selektiv erhalten.', True, 'Grundlage der Plastizität.', 'use it or lose it')
tf('pe1-tf-32', PL, 'Im Schulcutoff-Design vergleicht man Kinder, die sich im Alter um mehrere Jahre unterscheiden.', False, 'Die Kinder sind fast gleich alt (knapp vor bzw. nach dem Stichtag geboren), nur die einen werden eingeschult.', 'Schulcutoff Stichtag')

# ---- Lückentext (nur Begriffe)
gap('pe1-gap-01', LF, 'Unsere Umwelt verändert die Genomexpression; Gene werden an- oder abgeschaltet. Das nennt man {{Epigenetik}}.', 'Gleiche Gene bedeuten nicht zwingend gleiche Verhaltenssteuerung.', 'Epigenetik')
gap('pe1-gap-02', LF, 'Ein Merkmal ruft typische Umweltreaktionen hervor: {{evozierte|evozierten}} Anlagewirkung.', 'Beispiel Intelligenz.', 'evoziert')
gap('pe1-gap-03', LF, 'Genetisch gesteuerte Ausbildung von Strukturen, bei der Erfahrung nicht der kritische Aspekt ist, heißt {{Reifung}}.', 'Im Gegensatz zu Lernen (Erfahrung und Übung).', 'Reifung')
gap('pe1-gap-04', ME, 'Beim Quasi-Experiment fehlt die {{Randomisierung|zufällige Zuteilung}}.', 'Bestehende Gruppen werden Schulungs- bzw. Kontrollgruppe.', 'Randomisierung')
gap('pe1-gap-05', ME, 'Beim Längsschnitt können Teilnehmende verloren gehen. Das nennt man {{Drop-out|Dropout|Drop out}}.', 'Außerdem kann wiederholte Testung die externe Validität beeinträchtigen.', 'Drop-out')
gap('pe1-gap-06', GH, 'Die Isolation von Axonen zur effizienteren Reizleitung heißt {{Myelinisierung}}.', 'Sie setzt sich bis ins junge Erwachsenenalter fort.', 'Myelinisierung')
gap('pe1-gap-07', GH, 'Der Abbau überschüssiger Synapsen heißt {{Pruning|Eliminierung}}.', 'Etwa 40 % der Synapsen aus der Synaptogenese werden abgebaut.', 'Pruning')
gap('pe1-gap-08', PL, 'Bei der {{erfahrungserwartenden}} Plastizität erwartet das Gehirn verlässlichen Input, den jeder Mensch bekommt.', 'Es gibt sensible Phasen.', 'erfahrungserwartend KLAERUNG')
gap('pe1-gap-09', GH, 'Der {{Frontalcortex|präfrontale Cortex|Frontallappen}} gilt als Exekutive des Gehirns und wird als letztes entwickelt.', 'Er steuert Aufmerksamkeit, Impulskontrolle, Vorhersagen von Konsequenzen und Prioritäten.', 'Frontalcortex')

assert len({c['key'] for c in CARDS}) == len(CARDS)
assert len({i['id'] for i in ITEMS}) == len(ITEMS)
