import random


def erstelle_karten():
    farben = ["Kreuz", "Pik", "Herz", "Karo"]
    symbole = ["2", "3", "4", "5", "6", "7", "8", "9", "10",
               "Bube", "Dame", "Koenig", "Ass"]
    werte = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
    karten = []

    for farbe in farben:
        for i in range(len(symbole)):
            karten.append((werte[i], symbole[i], farbe))

    return karten


def ziehe_karten(karten):
    return random.sample(karten, 5)


def werte_der_karten(hand):
    werte = []
    for karte in hand:
        werte.append(karte[0])
    return werte


def anzahl_der_werte(hand):
    werte = werte_der_karten(hand)
    anzahl = {}

    for wert in werte:
        if wert not in anzahl:
            anzahl[wert] = 0
        anzahl[wert] += 1

    return list(anzahl.values())


def ist_paar(hand):
    return sorted(anzahl_der_werte(hand)) == [1, 1, 1, 2]


def ist_zwei_paare(hand):
    return sorted(anzahl_der_werte(hand)) == [1, 2, 2]


def ist_drilling(hand):
    return sorted(anzahl_der_werte(hand)) == [1, 1, 3]


def ist_poker(hand):
    return sorted(anzahl_der_werte(hand)) == [1, 4]


def ist_full_house(hand):
    return sorted(anzahl_der_werte(hand)) == [2, 3]


def ist_strasse(hand):
    werte = werte_der_karten(hand)
    werte.sort()

    if werte == [2, 3, 4, 5, 14]:
        return True

    return werte[4] - werte[0] == 4 and len(set(werte)) == 5


def ist_flush(hand):
    farben = []
    for karte in hand:
        farben.append(karte[2])

    return len(set(farben)) == 1


def ist_straight_flush(hand):
    return ist_strasse(hand) and ist_flush(hand)


def ist_royal_flush(hand):
    werte = werte_der_karten(hand)
    return ist_flush(hand) and sorted(werte) == [10, 11, 12, 13, 14]


def bestimme_kombination(hand):
    if ist_royal_flush(hand):
        return "Royal Flush"
    if ist_straight_flush(hand):
        return "Straight Flush"
    if ist_poker(hand):
        return "Poker"
    if ist_full_house(hand):
        return "Full House"
    if ist_flush(hand):
        return "Flush"
    if ist_strasse(hand):
        return "Strasse"
    if ist_drilling(hand):
        return "Drilling"
    if ist_zwei_paare(hand):
        return "Zwei Paare"
    if ist_paar(hand):
        return "Paar"
    return "Hohe Karte"


def gib_hand_aus(hand):
    for karte in hand:
        print(karte[1], "von", karte[2])


def main():
    anzahl_spiele = 100000
    karten = erstelle_karten()
    zaehler = {
        "Royal Flush": 0,
        "Straight Flush": 0,
        "Poker": 0,
        "Full House": 0,
        "Flush": 0,
        "Strasse": 0,
        "Drilling": 0,
        "Zwei Paare": 0,
        "Paar": 0,
        "Hohe Karte": 0
    }

    hand = ziehe_karten(karten)
    print("Zufaellige Hand:")
    gib_hand_aus(hand)
    print("Kombination:", bestimme_kombination(hand))
    print()

    for i in range(anzahl_spiele):
        hand = ziehe_karten(karten)
        kombination = bestimme_kombination(hand)
        zaehler[kombination] += 1

    theoretische_werte = {
        "Royal Flush": 0.000154,
        "Straight Flush": 0.001385,
        "Poker": 0.024010,
        "Full House": 0.144058,
        "Flush": 0.196540,
        "Strasse": 0.392465,
        "Drilling": 2.112845,
        "Zwei Paare": 4.753902,
        "Paar": 42.256903,
        "Hohe Karte": 50.117739
    }

    print("Ergebnis nach", anzahl_spiele, "Spielen:")
    for kombination in zaehler:
        prozent = zaehler[kombination] / anzahl_spiele * 100
        print(kombination, ":", zaehler[kombination], "=", round(prozent, 4), "%")
        print("Richtiger Anteil:", theoretische_werte[kombination], "%")


if __name__ == "__main__":
    main()
