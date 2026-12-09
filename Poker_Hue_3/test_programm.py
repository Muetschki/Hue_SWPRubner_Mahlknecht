# python -m pytest
# python -m unittest
import unittest

from Programm import bestimme_kombination, ist_flush, ist_strasse


class TestPoker(unittest.TestCase):
    def regeln(self) -> tuple[
        set[int],
        set[int],
        dict[tuple[int, ...], str],
        dict[str, str],
    ]:
        # Testdaten, dieselben Regeln wie in main().
        rad_werte = {14, 2, 3, 4, 5}
        royal_werte = {10, 11, 12, 13, 14}
        namen = {
            "royal": "Royal Flush",
            "straight_flush": "Straight Flush",
            "flush": "Flush",
            "strasse": "Strasse",
            "hoch": "Hohe Karte",
        }
        muster = {
            (4, 1): "Vierling",
            (3, 2): "Full House",
            (3, 1, 1): "Drilling",
            (2, 2, 1): "Zwei Paare",
            (2, 1, 1, 1): "Ein Paar",
        }
        return rad_werte, royal_werte, muster, namen

    def test_ist_flush(self) -> None:
        # Fuenf gleiche Farben sind ein Flush, eine fremde Farbe nicht.
        herz = [
            (10, "10", "Herz"),
            (14, "Ass", "Herz"),
            (2, "2", "Herz"),
            (8, "8", "Herz"),
            (6, "6", "Herz"),
        ]
        gemischt = [
            (10, "10", "Herz"),
            (14, "Ass", "Pik"),
            (2, "2", "Herz"),
            (8, "8", "Herz"),
            (6, "6", "Herz"),
        ]
        self.assertTrue(ist_flush(herz))
        self.assertFalse(ist_flush(gemischt))

    def test_ist_strasse(self) -> None:
        # Normale Strasse und Rad gelten, eine Luecke nicht.
        rad_werte, _royal, _muster, _namen = self.regeln()
        normal = [
            (7, "7", "Herz"),
            (8, "8", "Pik"),
            (9, "9", "Kreuz"),
            (10, "10", "Karo"),
            (11, "Bube", "Herz"),
        ]
        rad = [
            (14, "Ass", "Herz"),
            (2, "2", "Pik"),
            (3, "3", "Kreuz"),
            (4, "4", "Karo"),
            (5, "5", "Herz"),
        ]
        luecke = [
            (7, "7", "Herz"),
            (8, "8", "Pik"),
            (9, "9", "Kreuz"),
            (10, "10", "Karo"),
            (12, "Dame", "Herz"),
        ]
        self.assertTrue(ist_strasse(normal, rad_werte))
        self.assertTrue(ist_strasse(rad, rad_werte))
        self.assertFalse(ist_strasse(luecke, rad_werte))

    def test_bestimme_kombination(self) -> None:
        # Jede der zehn Kombinationen bekommt ihren Namen.
        rad, royal, muster, namen = self.regeln()

        def name_von(hand: list[tuple[int, str, str]]) -> str:
            return bestimme_kombination(
                hand, rad, royal, muster, namen,
            )

        self.assertEqual(name_von([
            (10, "10", "Herz"),
            (11, "Bube", "Herz"),
            (12, "Dame", "Herz"),
            (13, "Koenig", "Herz"),
            (14, "Ass", "Herz"),
        ]), "Royal Flush")
        self.assertEqual(name_von([
            (14, "Ass", "Herz"),
            (2, "2", "Herz"),
            (3, "3", "Herz"),
            (4, "4", "Herz"),
            (5, "5", "Herz"),
        ]), "Straight Flush")
        self.assertEqual(name_von([
            (9, "9", "Herz"),
            (9, "9", "Pik"),
            (9, "9", "Kreuz"),
            (9, "9", "Karo"),
            (2, "2", "Herz"),
        ]), "Vierling")
        self.assertEqual(name_von([
            (8, "8", "Herz"),
            (8, "8", "Pik"),
            (8, "8", "Kreuz"),
            (4, "4", "Karo"),
            (4, "4", "Herz"),
        ]), "Full House")
        self.assertEqual(name_von([
            (2, "2", "Herz"),
            (5, "5", "Herz"),
            (7, "7", "Herz"),
            (9, "9", "Herz"),
            (12, "Dame", "Herz"),
        ]), "Flush")
        self.assertEqual(name_von([
            (2, "2", "Herz"),
            (3, "3", "Pik"),
            (4, "4", "Kreuz"),
            (5, "5", "Karo"),
            (6, "6", "Herz"),
        ]), "Strasse")
        self.assertEqual(name_von([
            (6, "6", "Herz"),
            (6, "6", "Pik"),
            (6, "6", "Kreuz"),
            (2, "2", "Karo"),
            (9, "9", "Herz"),
        ]), "Drilling")
        self.assertEqual(name_von([
            (11, "Bube", "Herz"),
            (11, "Bube", "Pik"),
            (4, "4", "Kreuz"),
            (4, "4", "Karo"),
            (8, "8", "Herz"),
        ]), "Zwei Paare")
        self.assertEqual(name_von([
            (10, "10", "Herz"),
            (10, "10", "Pik"),
            (3, "3", "Kreuz"),
            (7, "7", "Karo"),
            (9, "9", "Herz"),
        ]), "Ein Paar")
        self.assertEqual(name_von([
            (2, "2", "Herz"),
            (5, "5", "Pik"),
            (7, "7", "Kreuz"),
            (9, "9", "Karo"),
            (12, "Dame", "Herz"),
        ]), "Hohe Karte")


if __name__ == "__main__":
    unittest.main()
