"""Sehr einfache Beispiele zu Kontrollstrukturen in Python.

Die Beispiele sind so geschrieben, dass man sie direkt lesen und verstehen kann.
"""


print("IF-Beispiel")
alter = 15

if alter >= 18:
	print("Du bist volljährig.")
else:
	print("Du bist noch nicht volljährig.")

print("Erklärung: if prüft eine Bedingung.")
print("Wenn die Bedingung wahr ist, wird der erste Teil ausgeführt.")
print("Sonst wird der else-Teil ausgeführt.")


print("\nFOR-Schleife")
for zahl in range(1, 4):
	print("Zahl:", zahl)

print("Erklärung: for wiederholt etwas für jeden Wert in einer Folge.")
print("range(1, 4) bedeutet: 1, 2, 3.")


print("\nWHILE-Schleife")
zaehler = 1
while zaehler <= 3:
	print("Zaehler:", zaehler)
	zaehler += 1

print("Erklärung: while läuft so lange, wie die Bedingung wahr ist.")
print("Der Zaehler wird jedes Mal größer, damit die Schleife irgendwann stoppt.")


print("\nBREAK")
for zahl in range(1, 6):
	if zahl == 3:
		print("3 wurde gefunden, die Schleife stoppt jetzt.")
		break
	print("Noch nicht 3:", zahl)

print("Erklärung: break beendet eine Schleife sofort.")
print("Hier stoppt die Schleife, sobald die Zahl 3 kommt.")


print("\nPASS")
for zahl in range(1, 4):
	if zahl == 2:
		pass
	else:
		print("Die Zahl ist nicht 2:", zahl)

print("Erklärung: pass bedeutet 'hier passiert absichtlich nichts'.")
print("Man benutzt es oft als Platzhalter, wenn man später etwas einfügen will.")


print("\nTRY-EXCEPT")
try:
	zahl1 = 10
	zahl2 = 0
	ergebnis = zahl1 / zahl2
	print(ergebnis)
except ZeroDivisionError:
	print("Man kann nicht durch 0 teilen.")

print("Erklärung: try-except fängt Fehler ab.")
print("Wenn im try-Teil ein Fehler passiert, läuft das Programm im except-Teil weiter.")


print("\nKurze Erklärungen")
print("if: Entscheidet zwischen zwei Wegen.")
print("for: Geht eine Liste oder einen Zahlenbereich durch.")
print("while: Wiederholt etwas, solange die Bedingung wahr ist.")
print("break: Beendet eine Schleife sofort.")
print("pass: Macht absichtlich nichts.")
print("try-except: Fängt Fehler ab, damit das Programm nicht abstürzt.")
