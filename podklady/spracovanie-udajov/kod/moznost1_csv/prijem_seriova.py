"""Príjem merania z USB (sériovej linky) a uloženie do CSV.

Prijímacia doska (LoRa) vypíše každé prijaté meranie ako jeden riadok JSON:
  {"station":1,"msg_id":17,"soil_moisture":42.5,"air_temp":21.3,"air_humidity":55,"battery":3.9}
Riadky, ktoré nie sú JSON (ladiace výpisy dosky), sa ticho preskočia.

Použitie:
  pip install pyserial
  python3 prijem_seriova.py COM3            (Windows)
  python3 prijem_seriova.py /dev/ttyUSB0    (Linux)
  python3 prijem_seriova.py --subor cesta   (čítanie z textového súboru/zariadenia, na skúšky)
"""
import argparse, json
from ulozit_csv import uloz


def spracuj_riadok(riadok: str):
    """Vráti 'ulozene' / 'duplikat' / 'chyba', alebo None ak riadok nie je meranie."""
    riadok = riadok.strip()
    if not riadok.startswith("{"):
        return None                       # ladiaci výpis dosky
    try:
        m = json.loads(riadok)
    except json.JSONDecodeError:
        print("Poškodený riadok:", riadok[:80])
        return "chyba"
    if not isinstance(m, dict):
        return "chyba"
    return uloz(m)


def riadky_zo_serioveho_portu(port, baud):
    import serial                          # pip install pyserial
    with serial.Serial(port, baud, timeout=1) as s:
        while True:
            riadok = s.readline().decode("utf-8", errors="replace")
            if riadok:
                yield riadok


def riadky_zo_suboru(cesta):
    with open(cesta, encoding="utf-8", errors="replace") as f:
        for riadok in f:
            yield riadok


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("port", nargs="?", help="napr. COM3 alebo /dev/ttyUSB0")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--subor", help="čítať z textového súboru namiesto sériového portu")
    a = ap.parse_args()
    zdroj = riadky_zo_suboru(a.subor) if a.subor else riadky_zo_serioveho_portu(a.port, a.baud)
    try:
        for r in zdroj:
            vysledok = spracuj_riadok(r)
            if vysledok:
                print(vysledok, "-", r.strip()[:70])
    except KeyboardInterrupt:
        print("Koniec.")
