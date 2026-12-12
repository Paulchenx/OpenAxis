# OpenAxis · Einstieg

[Website und Rechner](https://paulchenx.github.io/OpenAxis/) · [English](START.md) · [MIT-Werkzeuge](https://github.com/Paulchenx/OpenAxis/releases/download/v0.2.0-alpha.2/OpenAxis-Tools-0.2.0-alpha.2.zip) · [CAD für Privatnutzung](https://github.com/Paulchenx/OpenAxis/releases/download/v0.2.0-alpha.2/OpenAxis-CAD-0.2.0-alpha.2.zip)

OpenAxis untersucht einen sechsachsigen Roboterarm mit 600 mm angestrebter Reichweite und maximal 500 € Hardwarebudget. Die [Formstudie](../cad/README.md) ist ein veränderliches Beispielmodell. Es gibt noch keinen geprüften Prototyp und keine freigegebene Nutzlast.

## In fünf Minuten ausprobieren

Die ZIP-Datei mit den MIT-Werkzeugen entpacken und im Projektordner ein Terminal öffnen. Für die Berechnungen reicht Python 3.11 oder neuer ohne Zusatzpakete. Unter Windows funktioniert statt python auch py -3.13, falls diese Version installiert ist.

```sh
python -m unittest -v
python load_cases.py --payload 0.5
python drive_curve.py example_synthetic.csv --ratios 40 60 90 150
```

Die Spalte gravity_Nm für J2 sollte 9,59418 N·m zeigen. Davon entfallen 6,65118 N·m auf den angenommenen Arm samt Werkzeug und 2,943 N·m auf die zusätzliche Last. Alle Werte beziehen sich auf die waagerechte Modellstellung.

Die synthetische Motorkurve ergibt bei 60:1 etwa 5,24 N·m Reserve und bei 90:1 nur 1,25 N·m. Bei 150:1 fehlen Daten für 75 rad/s. Deshalb bleibt die Reserve leer. Der [Webrechner](https://paulchenx.github.io/OpenAxis/#calc) berechnet die Übersetzung an einem einzelnen Betriebspunkt. Er ersetzt keine Motorkennlinie.

## Modell und Mitarbeit

Die [FreeCAD-Datei](../cad/OpenAxis.FCStd) zeigt 84 Einzelkörper. Die [STEP-Datei](../cad/OpenAxis.step) dient dem Geometrieaustausch. Beide enthalten nur die Außenform. Die [Berechnungen](../Feasibility.md) verwenden eigene Massenannahmen. Die Drehansicht bewegt die Kamera um ein starres Modell.

[Offene Aufgaben](https://github.com/Paulchenx/OpenAxis/issues) · [Diskussionen](https://github.com/Paulchenx/OpenAxis/discussions) · [Entwicklungsplan](../ROADMAP.md)

Bitte gib bei eigenen Ergebnissen Einheiten, Quelle, Annahmen und eine reproduzierbare Befehlszeile an. Fragen und Beiträge sind auch auf Deutsch willkommen.

[Software unter MIT und private Nutzung der Beispielmodelle](../LICENSES/DE.md)
