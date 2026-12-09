import random


def erstelle_karten(farben: list[str], symbole: list[str], werte: list[int]) -> list[tuple[ int, str, str]]:
    # Baut das Deck aus den Listen, die main() uebergibt.
    karten: list[tuple[int, str, str]] = []
    for farbe in farben:
        for index, symbol in enumerate(symbole):
            karten.append((werte[index], symbol, farbe))
    return karten


def ziehe_karten(karten: list[tuple[int, str, str]], anzahl: int) -> list[tuple[int, str, str]]:
    # Zieht anzahl verschiedene Karten, ohne das Deck zu veraendern.
    return random.sample(karten, anzahl)


def werte_der_karten(hand: list[tuple[int, str, str]]) -> list[int]:
    # Nimmt aus jeder Karte nur den Zahlenwert.
    return [wert for wert, _symbol, _farbe in hand]


def anzahl_der_werte(hand: list[tuple[int, str, str]]) -> list[int]:
    # Zaehlt, wie oft jeder Kartenwert in der Hand vorkommt.
    zaehler: dict[int, int] = {}
    for wert in werte_der_karten(hand):
        if wert in zaehler:
            zaehler[wert] += 1
        else:
            zaehler[wert] = 1
    return list(zaehler.values())


def ist_flush(hand: list[tuple[int, str, str]]) -> bool:
    # True, wenn jede Karte dieselbe Farbe hat wie die erste.
    _wert, _symbol, erste_farbe = hand[0]
    farben = {farbe for _wert, _symbol, farbe in hand}
    return farben == {erste_farbe}


def ist_strasse(hand: list[tuple[int, str, str]], rad_werte: set[int]) -> bool:
    # True bei aufeinanderfolgenden Werten oder beim Rad Ass-2-3-4-5.
    werte: set[int] = set(werte_der_karten(hand))
    laenge: int = len(hand)
    # Aufeinanderfolgend: groesster minus kleinster + 1 == Anzahl.
    normal: bool = (
        len(werte) == laenge
        and max(werte) - min(werte) + 1 == laenge
    )
    # Ternaerer Operator ueber ein Tuple:
    # False/0 liefert die normale Pruefung, True/1 das Rad.
    return (normal, True)[werte == rad_werte]


def bestimme_kombination(hand: list[tuple[int, str, str]], rad_werte: set[int], royal_werte: set[int],
    muster: dict[tuple[int, ...], str],
    namen: dict[str, str],
) -> str:
    # Ordnet der Hand genau eine Kombination zu.
    haeufigkeiten = tuple(sorted(anzahl_der_werte(hand),
        reverse=True,
    ))
    flush: bool = ist_flush(hand)
    strasse: bool = ist_strasse(hand, rad_werte)
    werte: set[int] = set(werte_der_karten(hand))

    # Farbe und Strasse zuerst: Vierling und Full House
    # haben bei echten Karten nie nur eine Farbe.
    if flush and strasse and werte == royal_werte:
        return namen["royal"]
    if flush and strasse:
        return namen["straight_flush"]
    if flush:
        return namen["flush"]
    if strasse:
        return namen["strasse"]
    return muster.get(haeufigkeiten, namen["hoch"])


def simuliere(
    anzahl_spiele: int,
    karten: list[tuple[int, str, str]],
    karten_pro_hand: int,
    rad_werte: set[int],
    royal_werte: set[int],
    muster: dict[tuple[int, ...], str],
    namen: dict[str, str],
) -> dict[str, int]:
    # Zieht wiederholt Haende und zaehlt die Kombinationen.
    ergebnisse: dict[str, int] = {}
    for _ in range(anzahl_spiele):
        hand: list[tuple[int, str, str]] = ziehe_karten(
            karten, karten_pro_hand,
        )
        name: str = bestimme_kombination(
            hand,
            rad_werte,
            royal_werte,
            muster,
            namen,
        )
        if name in ergebnisse:
            ergebnisse[name] += 1
        else:
            ergebnisse[name] = 1
    return ergebnisse


def main() -> None:
    # Alle Fixwerte stehen nur hier und werden weitergegeben.
    farben: list[str] = ["Kreuz", "Pik", "Herz", "Karo"]
    symbole: list[str] = [
        "2", "3", "4", "5", "6", "7", "8", "9", "10",
        "Bube", "Dame", "Koenig", "Ass",
    ]
    werte: list[int] = list(range(2, 15))
    karten_pro_hand: int = 5
    rad_werte: set[int] = {14, 2, 3, 4, 5}
    royal_werte: set[int] = {10, 11, 12, 13, 14}
    prozent_faktor: int = 100
    namen: dict[str, str] = {
        "royal": "Royal Flush",
        "straight_flush": "Straight Flush",
        "vierling": "Vierling",
        "full_house": "Full House",
        "flush": "Flush",
        "strasse": "Strasse",
        "drilling": "Drilling",
        "zwei_paare": "Zwei Paare",
        "ein_paar": "Ein Paar",
        "hoch": "Hohe Karte",
    }
    muster: dict[tuple[int, ...], str] = {
        (4, 1): namen["vierling"],
        (3, 2): namen["full_house"],
        (3, 1, 1): namen["drilling"],
        (2, 2, 1): namen["zwei_paare"],
        (2, 1, 1, 1): namen["ein_paar"],
    }
    theorie: dict[str, float] = {
        namen["royal"]: 0.000154,
        namen["straight_flush"]: 0.001385,
        namen["vierling"]: 0.024010,
        namen["full_house"]: 0.144058,
        namen["flush"]: 0.196540,
        namen["strasse"]: 0.392465,
        namen["drilling"]: 2.112845,
        namen["zwei_paare"]: 4.753902,
        namen["ein_paar"]: 42.256903,
        namen["hoch"]: 50.117739,
    }

    try:
        # Eingabe im Terminal. int() wirft ValueError bei Text.
        eingabe: str = input("Anzahl der Simulationen: ")
        try:
            anzahl: int = int(eingabe)
        except ValueError:
            raise ValueError(
                f"'{eingabe}' ist keine ganze Zahl."
            )
        if anzahl < 1:
            raise ValueError(
                "Die Anzahl muss mindestens 1 sein."
            )

        karten: list[tuple[int, str, str]] = erstelle_karten(
            farben, symbole, werte,
        )
        ergebnisse: dict[str, int] = simuliere(
            anzahl,
            karten,
            karten_pro_hand,
            rad_werte,
            royal_werte,
            muster,
            namen,
        )

        for name, theorie_prozent in theorie.items():
            treffer: int = ergebnisse.get(name, 0)
            simulation: float = treffer / anzahl * prozent_faktor
            # f-string: .2f = Float auf 2 Nachkommastellen.
            print(
                f"{name:<15} {treffer:6} | "
                f"{simulation:6.2f}% | "
                f"Theorie {theorie_prozent:6.2f}%"
            )
    except ValueError as fehler:
        print(f"Eingabe fehlerhaft: {fehler}")
    except Exception as fehler:
        print(f"Unerwarteter Fehler: {fehler}")


if __name__ == "__main__":
    main()
