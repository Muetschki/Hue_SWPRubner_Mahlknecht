# =============================================================================
# PYTHON KONTROLLSTRUKTUREN - für Java-Umsteiger
# Ausführen mit:  python kontrollstrukturen.py
# =============================================================================
#
# DIE WICHTIGSTE REGEL VORAB (größter Unterschied zu Java):
#
#   Java:    if (x > 5) { ... }        -> Blöcke mit geschweiften Klammern {}
#   Python:  if x > 5:                 -> Blöcke mit DOPPELPUNKT + EINRÜCKUNG
#                ...
#
#   - Kein Semikolon am Zeilenende nötig.
#   - Die Einrückung (üblich: 4 Leerzeichen) IST die Blockstruktur.
#     Falsch eingerückt = Fehler oder falsches Verhalten.
#   - Klammern um Bedingungen sind nicht nötig.
#   - Kommentare beginnen mit #  (Java: //)
#
# Logische Operatoren:
#   Java: &&   ||   !     ->   Python: and   or   not
#   Java: true/false/null ->   Python: True / False / None  (Großschreibung!)
# =============================================================================


# -----------------------------------------------------------------------------
# 1) IF / ELIF / ELSE
# -----------------------------------------------------------------------------
# Java:   if (...) {...} else if (...) {...} else {...}
# Python: if ...:  elif ...:  else:
#         "else if" heißt in Python "elif".

print("--- 1) if / elif / else ---")

alter = 20

if alter < 13:
    print("Kind")
elif alter < 18:
    print("Jugendlicher")
elif alter >= 18 and alter < 65:   # 'and' statt '&&'
    print("Erwachsener")
else:
    print("Senior")

# Python erlaubt auch verkettete Vergleiche (gibt es in Java nicht):
if 18 <= alter < 65:
    print("Verkettet: zwischen 18 und 64")

# Wahrheitswerte: Nicht nur boolean zählt als Bedingung.
# Als "falsch" gelten: False, None, 0, 0.0, "" (leerer String), [] (leere Liste)
# Alles andere gilt als "wahr".
name = ""
if not name:                        # 'not' statt '!'
    print("Name ist leer")


# -----------------------------------------------------------------------------
# 2) SCHLEIFEN: for und while
# -----------------------------------------------------------------------------

print("\n--- 2a) for-Schleife ---")

# Die Python-for-Schleife ist wie Javas for-each:
#   Java:   for (String s : liste) {...}
#   Python: for s in liste:
#
# Es gibt KEINE klassische for(int i=0; i<5; i++)-Schleife.
# Stattdessen: range(...) erzeugt eine Zahlenfolge.
#   range(5)        -> 0, 1, 2, 3, 4     (Ende ist NICHT enthalten)
#   range(2, 5)     -> 2, 3, 4
#   range(0, 10, 3) -> 0, 3, 6, 9        (dritter Wert = Schrittweite)

for i in range(5):
    print("i =", i)

fruechte = ["Apfel", "Birne", "Kirsche"]   # Liste (ähnlich ArrayList)
for frucht in fruechte:
    print("Frucht:", frucht)


print("\n--- 2b) while-Schleife ---")

# Wie in Java, nur mit Doppelpunkt und Einrückung.
# Es gibt KEIN do-while in Python.
# Es gibt auch kein i++ -> stattdessen i += 1

zaehler = 0
while zaehler < 3:
    print("zaehler =", zaehler)
    zaehler += 1


# -----------------------------------------------------------------------------
# 3) BREAK (und CONTINUE)
# -----------------------------------------------------------------------------
# Funktioniert genau wie in Java:
#   break    -> beendet die Schleife sofort
#   continue -> springt zum nächsten Durchlauf

print("\n--- 3) break und continue ---")

for zahl in range(1, 10):
    if zahl == 3:
        continue            # 3 überspringen
    if zahl == 6:
        break               # bei 6 die ganze Schleife beenden
    print("zahl =", zahl)    # Ausgabe: 1, 2, 4, 5

# Python-Besonderheit: for/while können ein 'else' haben!
# Der else-Block läuft nur, wenn die Schleife NICHT per break beendet wurde.
for zahl in range(1, 4):
    if zahl == 10:
        break
else:
    print("Schleife ohne break beendet")


# -----------------------------------------------------------------------------
# 4) PASS
# -----------------------------------------------------------------------------
# 'pass' bedeutet: "tue nichts". Es ist ein Platzhalter.
# Warum nötig? Ein Block darf in Python nicht leer sein (kein leeres {} wie
# in Java). Wenn du einen Block später füllen willst, schreibst du 'pass'.

print("\n--- 4) pass ---")

punkte = 50

if punkte > 100:
    pass                    # TODO: später Bonus-Logik einbauen
else:
    print("Keine Sonderbehandlung nötig")

# Auch für leere Funktionen/Klassen üblich:
def noch_nicht_fertig():
    pass                    # ohne pass -> SyntaxError


# -----------------------------------------------------------------------------
# 5) TRY / EXCEPT (/ ELSE / FINALLY)
# -----------------------------------------------------------------------------
# Java:   try {...} catch (Exception e) {...} finally {...}
# Python: try:  except Exception as e:  else:  finally:
#
#   try      -> Code, der einen Fehler auslösen könnte
#   except   -> wird bei Fehler ausgeführt (entspricht catch)
#   else     -> läuft nur, wenn KEIN Fehler auftrat (gibt es in Java nicht)
#   finally  -> läuft IMMER, egal ob Fehler oder nicht (wie in Java)
#
# Wichtige Exception-Typen:
#   ZeroDivisionError  -> Division durch 0
#   ValueError         -> falscher Wert, z.B. int("abc")
#   IndexError         -> Listenindex existiert nicht
#   KeyError           -> Schlüssel im Dictionary fehlt
#
# Es gibt keine "checked exceptions" wie in Java: Du musst nichts deklarieren
# (kein 'throws').

print("\n--- 5) try / except ---")

def teile(a, b):
    try:
        ergebnis = a / b
    except ZeroDivisionError:
        print("Fehler: Division durch 0 nicht möglich")
        return None
    else:
        print("Kein Fehler aufgetreten")
        return ergebnis
    finally:
        print("finally: läuft immer")

print("Ergebnis:", teile(10, 2))
print("Ergebnis:", teile(10, 0))

# Mehrere except-Blöcke (wie mehrere catch in Java):
eingabe = "abc"
try:
    zahl = int(eingabe)                 # löst ValueError aus
    print("Zahl:", zahl)
except ValueError as e:                 # 'as e' = Fehlerobjekt
    print("Keine gültige Zahl:", e)
except Exception as e:                  # allgemeiner Fallback (zuletzt!)
    print("Anderer Fehler:", e)

# Eigenen Fehler auslösen: 'raise' (Java: throw)
# raise ValueError("Ungültiger Wert")


# -----------------------------------------------------------------------------
# KURZE ÜBERSICHT JAVA vs. PYTHON
# -----------------------------------------------------------------------------
#  Java                         Python
#  ---------------------------  ------------------------------
#  { ... }                      : + Einrückung
#  else if                      elif
#  && || !                      and or not
#  for (int i=0;i<5;i++)        for i in range(5):
#  for (x : liste)              for x in liste:
#  do { } while ()              (gibt es nicht)
#  leerer Block {}              pass
#  catch (Exception e)          except Exception as e:
#  throw new X()                raise X()
#  i++                          i += 1
#  true / false / null          True / False / None
#  switch                       match/case (ab Python 3.10)
# -----------------------------------------------------------------------------