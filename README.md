# PC-537 · Wann der Druck einer aktiven Flüssigkeit von der Wand unabhängig ist

**Gleiche Dichte und gleiche Aktivität im Inneren garantieren noch keinen gleichen Wanddruck.** Entscheidend ist, wie viel normalen Impuls die Teilchen, das Lösungsmittel und gegebenenfalls das Substrat an die gemessene Fläche abgeben. Wir geben ein notwendiges und hinreichendes Kriterium für eine ausdrücklich festgelegte Familie von Wänden an. Es liefert auch den kleinsten und größten möglichen Druck bei gleichen Messwerten im Inneren.

Für das Kriterium verfolgt man einen vollständigen Abschnitt der Bewegung, etwa vom Eintritt in die Wandschicht bis zum nächsten Eintritt nach einer Rückkehr ins Innere. Aus dem mikroskopischen Modell braucht man die mittlere Dauer, den an die Wand abgegebenen Impuls, die nächste Eintrittsverteilung und die festgehaltenen Messgrößen im Inneren. Bei endlich vielen Eintrittszuständen ist der Test ein lineares Gleichungssystem. Bei räumlich kontinuierlichen Modellen gibt es die entsprechende Formulierung mit Verteilungen. Für gekoppelte Änderungen einer Wandbeschichtung wird ein eigener Test angegeben. [Kriterium, Voraussetzungen und Rechenbeispiele](criterion.md)

| Physikalische Frage | Ergebnis |
|---|---|
| Können zwei Wände im selben trockenen aktiven Gas unterschiedlich belastet werden? | Ja. Bei gleicher Ankunftsrate, Kontaktzeit und Dichte misst die Wand, die den Antrieb während des Kontakts zur Seite dreht, nur 43,38 % der Vergleichswand. Eine andere Familie von Drehbewegungen lässt den Druck exakt gleich. [Geschlossener Behälter und Simulation](walls.md) |
| Kann ein aktives Gas mit gegenseitiger Ausrichtung oder dichteabhängigem Vortrieb trotzdem eine Druckgleichung haben? | Ja. Wir konstruieren eine Teilchenklasse, in der sich ein Impuls über Teilchenpaare überträgt. Der Druck ist aus den Korrelationen im Inneren berechenbar. Für ein ideales Gas wird außerdem gezeigt, wie sich bei Trägheit und Eigenrotation die Bewegung der Teilchen und ihr aktiver Impuls zum Wanddruck addieren. [Trockene Fluide](dry.md) |
| Welche Kraft misst eine durchlässige Membran in einer Suspension? | Für eine ruhende Modell-Suspension ist die Kraft gleich der hydrostatischen Druckdifferenz des Lösungsmittels. Eine exakt gelöste Familie zeigt, wann verschiedene Membranen bei gleichem Teilchenzustand und gleichem Referenzreservoir dieselbe Druckdifferenz ergeben. Bei einer räumlich strukturierten Wand kann die Kraft auf ein einzelnes Flächenelement vom Mittelwert abweichen. [Lösungsmittel, Membran und lokale Wandlast](wet.md) |

Die mechanische Bilanz verbindet eine Messung im Inneren mit dem tatsächlichen Kraftaufnehmer. Sie erfasst seitlich abfließenden Impuls, Kräfte des Substrats und Unterschiede zwischen normaler und tangentialer Spannung bei gekrümmten Wänden. Ein gleicher Druck mehrerer Wände und seine Gleichheit mit einer bestimmten separat berechneten Spannung im Inneren lassen sich getrennt prüfen. [Kraftbilanz und Krümmungsfehler](balance.md)

## Quellen und Reproduktion

Solon und Kollegen haben die generische Wandabhängigkeit und wichtige Ausnahmen für aktive Teilchen gezeigt. Die Arbeiten zum aktiven Impuls, zur gemittelten Belastung strukturierter Wände und zum Lösungsmittel beim osmotischen Druck bilden die Grundlage des Vergleichs. Der Beitrag enthält mathematische Beweise und Simulationen. Eine neue Labormessung gehört nicht dazu. [Offizielle Aufgabe](https://openrsi.foundation/openrsi-physics/#commons/p/PC-537) · [Solon et al.](https://doi.org/10.1038/nphys3377) · [Fily et al.](https://arxiv.org/abs/1704.06499) · [Nikola et al.](https://arxiv.org/abs/1512.05697) · [Rodenburg et al.](https://arxiv.org/abs/1609.08163)

Die vier Programme laufen vom Projektordner mit der Python-Standardbibliothek. Die Zufallsrechnung hat einen festen Startwert. Die analytischen Beweise bestimmen die exakten Druckwerte.

~~~sh
python3 -I verify_criterion.py
python3 -I verify_dry.py
python3 -I verify_walls.py
python3 -I verify_wet.py
~~~

[Allgemeiner Test](criterion_output.txt) · [Trockene Fluide](dry_output.txt) · [Wandsimulation](walls_output.txt) · [Suspension und Membran](wet_output.txt) · [Arbeitsprotokoll](log.md)

Der Katalog sieht Expertenbegutachtung vor. Eine offizielle Entscheidung liegt für diesen lokalen Beitrag noch aus.
