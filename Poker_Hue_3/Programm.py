import random
from collections import Counter


# Eine Karte besteht aus Wert, Symbol und Farbe.
Karte = tuple[int, str, str]
Hand = list[Karte]


def erstelle_karten() -> list[Karte]:
    # Erstellt 52 Karten aus vier Farben und 13 Symbolen.
    farben: list[str] = ["Kreuz", "Pik", "Herz", "Karo"]
    symbole: list[str] = [
        "2", "3", "4", "5", "6", "7", "8", "9", "10",
        "Bube", "Dame", "Koenig", "Ass",
    ]
    werte: list[int] = list(range(2, 15))
    karten: list[Karte] = []

    for farbe in farben:
        for index, symbol in enumerate(symbole):
            karten.append((werte[index], symbol, farbe))

    return karten


def ziehe_karten(karten: list[Karte]) -> Hand:
    # Zieht fünf verschiedene Karten zufällig aus dem Stapel.
    return random.sample(karten, 5)


def werte_der_karten(hand: Hand) -> list[int]:
    # Gibt die Zahlenwerte aller Karten zurück.
    return [karte[0] for karte in hand]


def anzahl_der_werte(hand: Hand) -> list[int]:
    # Zählt mit Counter, wie oft jeder Kartenwert vorkommt.
    return list(Counter(werte_der_karten(hand)).values())


def ist_flush(hand: Hand) -> bool:
    # Prüft, ob die Menge der Farben nur eine Farbe enthält.
    return len({karte[2] for karte in hand}) == 1


def ist_strasse(hand: Hand) -> bool:
    # Prüft, ob fünf verschiedene Kartenwerte aufeinanderfolgen.
    werte: set[int] = set(werte_der_karten(hand))
    if werte == {14, 2, 3, 4, 5}:
        return True
    return len(werte) == 5 and max(werte) - min(werte) == 4


def bestimme_kombination(hand: Hand) -> str:
    # Bestimmt die Pokerkombination anhand von Häufigkeit, Farbe und Straße.
    haeufigkeiten: list[int] = sorted(anzahl_der_werte(hand), reverse=True)
    flush: bool = ist_flush(hand)
    strasse: bool = ist_strasse(hand)

    if flush and strasse and set(werte_der_karten(hand)) == {10, 11, 12, 13, 14}:
        return "Royal Flush"
    if flush and strasse:
        return "Straight Flush"
    if haeufigkeiten == [4, 1]:
        return "Vierling"
    if haeufigkeiten == [3, 2]:
        return "Full House"
    if flush:
        return "Flush"
    if strasse:
        return "Strasse"
    if haeufigkeiten == [3, 1, 1]:
        return "Drilling"
    if haeufigkeiten == [2, 2, 1]:
        return "Zwei Paare"
    if haeufigkeiten == [2, 1, 1, 1]:
        return "Ein Paar"
    return "Hohe Karte"


def simuliere(anzahl: int) -> Counter[str]:
    # Zieht Hände und zählt, wie oft jede Kombination vorkommt.
    karten: list[Karte] = erstelle_karten()
    ergebnisse: Counter[str] = Counter()

    for _ in range(anzahl):
        hand: Hand = ziehe_karten(karten)
        ergebnisse[bestimme_kombination(hand)] += 1

    return ergebnisse


def theoretische_prozentwerte() -> dict[str, float]:
    # Gibt die theoretischen Wahrscheinlichkeiten der Kombinationen zurück.
    return {
        "Royal Flush": 0.000154,
        "Straight Flush": 0.001385,
        "Vierling": 0.024010,
        "Full House": 0.144058,
        "Flush": 0.196540,
        "Strasse": 0.392465,
        "Drilling": 2.112845,
        "Zwei Paare": 4.753902,
        "Ein Paar": 42.256903,
        "Hohe Karte": 50.117739,
    }


def main() -> None:
    # Startet die Simulation und vergleicht sie mit den Theorie-Werten.
    anzahl: int = 100_000
    ergebnisse: Counter[str] = simuliere(anzahl)
    theorie: dict[str, float] = theoretische_prozentwerte()

    for name, theoretischer_wert in theorie.items():
        anzahl_kombinationen: int = ergebnisse[name]
        simulation_prozent: float = anzahl_kombinationen / anzahl * 100
        print(
            f"{name:15} {anzahl_kombinationen:6} | "
            f"{simulation_prozent:7.3f}% | Theorie: {theoretischer_wert:7.3f}%"
        )


if __name__ == "__main__":
    main()
