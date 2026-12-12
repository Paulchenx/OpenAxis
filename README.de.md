![OpenAxis · Entwurf eines Sechsachsroboters](assets/banner.png)

[English](README.md) · **Deutsch**　|　[Formstudie](cad/README.md) · [Entwicklungsplan](ROADMAP.md) · [Diskussionen](https://github.com/Paulchenx/OpenAxis/discussions)

# OpenAxis

OpenAxis ist ein Projekt für alle, die verstehen möchten, wie ein Roboterarm funktioniert. Unser Ziel ist ein bezahlbarer Sechsachsroboter, den Maker, Lernende und Bildungseinrichtungen in einer kleinen Werkstatt nachbauen und anpassen können.

**Wir stehen noch am Anfang.** Du kannst dir bereits den ersten CAD-Entwurf ansehen und die Berechnungen nachvollziehen. Einen funktionsfähigen Prototyp und eine Bauanleitung gibt es noch nicht.

<p align="center"><a href="cad/README.md"><img src="assets/rotation.gif" width="370" alt="Rundumansicht des silbernen OpenAxis-Arms mit blauen Gelenkkappen"></a></p>

> **Das ist ein Beispielmodell.** Die Kamera dreht sich um den Arm in einer festen Stellung. Form, Maße und Bauteile können sich noch ändern. [Standbild ansehen](cad/concept.png)

## Was wir vorhaben

Einen Greifer wechseln, ein verschlissenes Zahnrad ersetzen oder einen anderen Motor ausprobieren – das soll später möglich sein, ohne den ganzen Arm umzubauen. Dafür planen wir austauschbare Gelenkmodule, wechselbare Werkzeuge und bearbeitbare FreeCAD-Dateien.

| Entwicklungsziel | Was das für OpenAxis bedeutet |
|---|---|
| Sechs unabhängig steuerbare Achsen | Ein Werkzeug im Arbeitsraum positionieren und ausrichten. |
| 600 mm Reichweite | Gegenstände auf der Werkbank auch über größere Abstände erreichen. |
| Höchstens 500 € Hardwarekosten | Das Budget hat Vorrang. Welche Nutzlast möglich ist, müssen Versuche zeigen. |
| Fertigung in der eigenen Werkstatt | Möglichst viele Teile drucken und bei Bedarf handelsübliche Lager, Wellen und Metallrohre einsetzen. |

Alle Zahlen sind Zielwerte. Die tatsächlichen Gesamtkosten, die nutzbare Reichweite, die Genauigkeit und die Tragfähigkeit sind noch offen.

## Wo das Projekt steht

**Schon vorhanden** · Die [Modelle in FreeCAD und STEP](cad/README.md) zeigen die äußere Form. Die [Lastberechnung](Feasibility.md) und der [Kostenvergleich](Architecture.md) dokumentieren die Annahmen hinter dem Entwurf.

**Die nächste Frage** · Wie leicht können wir das Handgelenk machen? Ein Motor nahe der Basis könnte die Schulter entlasten. Dafür müsste er die Bewegung über einen längeren Weg übertragen. Ob der Antrieb dadurch zu stark nachgibt, wollen wir vor der Auswahl der Gelenke untersuchen.

**Langfristig** · Geplant sind eigene Getriebe, Steuerelektronik, Bewegungsplanung, ein Simulator und eine bebilderte Montageanleitung. Der [Entwicklungsplan](ROADMAP.md) zeigt, welche Prüfungen dafür noch anstehen.

## Anschauen und mitverfolgen

- [CAD-Beispiel für private Nutzung herunterladen](https://github.com/Paulchenx/OpenAxis/releases/download/v0.2.0-alpha.2/OpenAxis-CAD-0.2.0-alpha.2.zip) oder [die Python-Werkzeuge ausprobieren](guide/DE.md).
- Im [Änderungsprotokoll](CHANGELOG.md) halten wir veröffentlichte Meilensteine fest. Zwischen den Updates kann einige Zeit liegen.
- [Fragen stellen](https://github.com/Paulchenx/OpenAxis/discussions) oder [bei einer Berechnung mithelfen](https://github.com/Paulchenx/OpenAxis/issues). Beiträge auf Deutsch und Englisch sind willkommen.

[Mitmachen](CONTRIBUTING.md) · [Umgang miteinander](CODE_OF_CONDUCT.md) · [Sicherheit](SECURITY.md)

## Nutzungsrechte

[MIT-Werkzeuge als ZIP](https://github.com/Paulchenx/OpenAxis/releases/download/v0.2.0-alpha.2/OpenAxis-Tools-0.2.0-alpha.2.zip) · [Bedingungen für CAD](LICENSES/DE.md) · [Dateizuordnung](LICENSES/files.csv) · [Aktuelle Vorabversion](https://github.com/Paulchenx/OpenAxis/releases/tag/v0.2.0-alpha.2)

Die [Softwarewerkzeuge](LICENSES/MIT.txt) dürfen unter MIT auch kommerziell genutzt werden. Das Beispielmodell darfst du privat und nichtkommerziell untersuchen, verändern und für dich nachbauen. Für Weitergabe oder kommerzielle Nutzung der erfassten Entwürfe brauchst du grundsätzlich eine gesonderte Erlaubnis. Bestehende Rechte bleiben erhalten. Logo und Markenauftritt sind vorbehalten. [Details auf Deutsch](LICENSES/DE.md) · [Geltungsbereich](LICENSE)
