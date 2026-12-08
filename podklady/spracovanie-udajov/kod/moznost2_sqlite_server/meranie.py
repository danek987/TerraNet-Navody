"""Spoločné funkcie: kontrola jedného merania."""
from datetime import datetime

POLIA = ["station", "msg_id", "time", "soil_moisture", "air_temp", "air_humidity", "battery"]
LIMITY = {            # (min, max) – hodnoty mimo rozsahu sa zahodia
    "soil_moisture": (0, 100),   # %
    "air_temp": (-40, 60),       # °C
    "air_humidity": (0, 100),    # %
    "battery": (2.5, 4.3),       # V (Li-ion)
}
STANICE = {1, 2, 3}


def skontroluj(m: dict) -> dict:
    """Vráti očistené meranie, alebo vyvolá ValueError/KeyError.

    station + msg_id jednoznačne určujú meranie. Stanica pri opakovanom
    odoslaní použije ten istý msg_id, takže duplikát sa dá rozpoznať.
    Pole 'time' je nepovinné – ak chýba, doplní ho prijímač."""
    chyba = [p for p in ("station", "msg_id", *LIMITY) if p not in m]
    if chyba:
        raise ValueError("chýba pole: " + ", ".join(chyba))
    if int(m["station"]) not in STANICE:
        raise ValueError("neznáma stanica")
    msg_id = int(m["msg_id"])
    if msg_id < 0:
        raise ValueError("msg_id musí byť >= 0")
    cas = m.get("time") or datetime.now().isoformat(timespec="seconds")
    datetime.fromisoformat(cas)  # overí formát času
    out = {"station": int(m["station"]), "msg_id": msg_id, "time": cas}
    for pole, (lo, hi) in LIMITY.items():
        hodnota = float(m[pole])
        if not lo <= hodnota <= hi:
            raise ValueError(f"{pole}={hodnota} mimo rozsahu {lo}..{hi}")
        out[pole] = hodnota
    return out
