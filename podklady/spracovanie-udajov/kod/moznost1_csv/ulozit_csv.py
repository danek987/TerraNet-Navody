"""Možnosť 1: ukladanie meraní do súboru CSV (jeden riadok = jedno meranie).
Duplikát (rovnaká dvojica station + msg_id) sa neuloží."""
import csv, os
from meranie import POLIA, skontroluj

SUBOR = "data.csv"
_videne = {}          # súbor -> množina už uložených (station, msg_id)


def _nacitaj_kluce(subor):
    if subor not in _videne:
        kluce = set()
        if os.path.exists(subor):
            with open(subor, encoding="utf-8") as f:
                kluce = {(int(r["station"]), int(r["msg_id"])) for r in csv.DictReader(f)}
        _videne[subor] = kluce
    return _videne[subor]


def uloz(m: dict, subor: str = SUBOR) -> str:
    """Vráti 'ulozene', 'duplikat' alebo 'chyba'."""
    try:
        r = skontroluj(m)
    except (ValueError, KeyError, TypeError) as e:
        print("Zahodené meranie:", e)
        return "chyba"
    kluce = _nacitaj_kluce(subor)
    kluc = (r["station"], r["msg_id"])
    if kluc in kluce:
        return "duplikat"
    nove = not os.path.exists(subor)
    with open(subor, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=POLIA)
        if nove:
            w.writeheader()          # hlavička iba v novom súbore
        w.writerow(r)
    kluce.add(kluc)
    return "ulozene"
