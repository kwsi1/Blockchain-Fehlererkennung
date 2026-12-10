# Blockchain-Fehlererkennung
Programm zum überprüfen von Blockchains auf ihre Richtigkeit.


# Blockchain-Experiment: Erkennung nachträglicher Datenveränderungen

## Projektbeschreibung

Dieses Python-Programm simuliert eine vereinfachte Blockchain und untersucht, wie nachträgliche Veränderungen an gespeicherten Transaktionsdaten erkannt werden können.

Das Experiment basiert auf der kryptografischen Hashfunktion **SHA-256**. Jeder Block enthält eine Transaktion, den Hashwert des vorherigen Blocks und einen eigenen Hashwert. Dadurch entsteht eine Verkettung zwischen den einzelnen Blöcken.

## Funktionsweise

Das Programm ermöglicht es dem Nutzer, selbst Transaktionsbeträge festzulegen und anschließend die Funktionsweise einer Blockchain zu untersuchen.

Folgende Funktionen sind enthalten:

- **Individuelle Transaktionen:** Der Nutzer legt die Beträge von drei Transaktionen selbst fest.
- **Hashberechnung:** Für jeden Block wird automatisch ein SHA-256-Hashwert berechnet.
- **Hash-Verkettung:** Jeder Block speichert den Hashwert seines Vorgängerblocks.
- **Gültigkeitsprüfung:** Das Programm überprüft, ob die gespeicherten Hashwerte und Verknüpfungen übereinstimmen.
- **Simulation einer Manipulation:** Der Nutzer kann einen beliebigen Block auswählen und dessen Transaktionsbetrag nachträglich verändern.
- **Hashwertvergleich:** Der ursprüngliche und der neu berechnete Hashwert werden gegenübergestellt.
- **Fehlererkennung:** Das Programm zeigt an, welche Blöcke durch die Veränderung ungültig geworden sind.

## Ziel des Experiments

Untersucht wird folgende Forschungsfrage:

**Wie können kryptografische Hashfunktionen und die Verkettung von Blöcken nachträgliche Datenveränderungen erkennbar machen?**

Durch die Veränderung eines Transaktionsbetrags wird sichtbar, dass sich der Hashwert des betroffenen Blocks verändert. Da nachfolgende Blöcke weiterhin auf den ursprünglichen Hashwert verweisen, wird die Verkettung ungültig.

## Verwendete Technologien

- Python 3
- SHA-256
- Python-Modul `hashlib`

Es werden keine zusätzlichen externen Python-Bibliotheken benötigt.

## Ausführung

1. Repository herunterladen oder klonen.
2. Die Datei `blockchain.py` mit Python 3 ausführen.
3. Drei eigene Transaktionsbeträge eingeben.
4. Die erzeugte Blockchain und ihre Hashwerte überprüfen.
5. Einen Block auswählen und den Transaktionsbetrag verändern.
6. Die erneute Gültigkeitsprüfung und die veränderten Hashwerte beobachten.

## Hinweis

Dieses Programm stellt eine vereinfachte Simulation einer Blockchain dar. Es veranschaulicht insbesondere die Hashberechnung und Hash-Verkettung. Funktionen realer Blockchains wie dezentrale Netzwerke, Konsensverfahren oder Proof of Work sind nicht implementiert. Außerdem wurde dieses Projekt mithilfe von KI erstellt, da ich persönlich noch nicht auf einem so hohen Python Stand bin!

## Hintergrund

Das Programm wurde im Rahmen eines experimentellen Projekts im Informatik-Leistungskurs am Eduard-Spranger-Gymnasium Landau entwickelt.
