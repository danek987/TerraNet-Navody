"""Možnosť 2: malý server (iba štandardná knižnica Pythonu + matplotlib).
   POST /data     – prijme meranie ako JSON, skontroluje a uloží do SQLite
                    200 "ulozene"  = nové meranie uložené
                    200 "duplikat" = už uložené (stanica môže prestať opakovať)
                    400            = neplatné meranie (opakovanie nepomôže)
                    401            = chýba/zlý token (ak je nastavený TERRANET_TOKEN)
   GET  /         – webová stránka s grafom
   GET  /graf.png – aktuálny graf (posledných 24 h dát)
   GET  /data.json?station=1&limit=10 – posledné merania ako JSON
Spustenie:  python3 server.py   (port 8000)"""
import io, json, os, sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from datetime import datetime, timedelta
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from meranie import skontroluj

DB = "merania.db"
TOKEN = os.environ.get("TERRANET_TOKEN")   # ak je nastavený, POST musí mať hlavičku X-Token


def db():
    c = sqlite3.connect(DB)
    c.execute("""CREATE TABLE IF NOT EXISTS merania (
        station INTEGER NOT NULL, msg_id INTEGER NOT NULL, time TEXT NOT NULL,
        soil_moisture REAL, air_temp REAL, air_humidity REAL, battery REAL,
        PRIMARY KEY (station, msg_id))""")      # PRIMARY KEY = ochrana pred duplikátmi
    return c


def uloz(m):
    with db() as c:
        cur = c.execute("""INSERT OR IGNORE INTO merania
            VALUES (:station,:msg_id,:time,:soil_moisture,:air_temp,:air_humidity,:battery)""", m)
    return cur.rowcount == 1                    # False = duplikát


def nacitaj(station=None, limit=None, od=None):
    q, p = "SELECT * FROM merania WHERE 1=1", []
    if station: q += " AND station=?"; p.append(station)
    if od: q += " AND time>=?"; p.append(od)
    q += " ORDER BY time DESC"
    if limit: q += " LIMIT ?"; p.append(limit)
    with db() as c:
        c.row_factory = sqlite3.Row
        return [dict(r) for r in c.execute(q, p)][::-1]


def graf_png():
    rows = nacitaj()
    if rows:
        koniec = datetime.fromisoformat(rows[-1]["time"])
        rows = [r for r in rows if datetime.fromisoformat(r["time"]) >= koniec - timedelta(hours=24)]
    fig, ax = plt.subplots(figsize=(9, 4))
    for st in (1, 2, 3):
        b = [(datetime.fromisoformat(r["time"]), r["soil_moisture"]) for r in rows if r["station"] == st]
        if b: ax.plot(*zip(*b), marker=".", label=f"Stanica {st}")
    ax.set_ylabel("Vlhkosť pôdy [%]"); ax.set_title("TerraNet – posledných 24 h")
    ax.grid(alpha=.3); ax.legend(); fig.autofmt_xdate(); fig.tight_layout()
    buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=110); plt.close(fig)
    return buf.getvalue()


STRANKA = b"""<!doctype html><meta charset=utf-8><meta http-equiv=refresh content=60>
<title>TerraNet</title><body style="font-family:sans-serif;max-width:960px;margin:2em auto">
<h1>TerraNet - merania</h1><img src="/graf.png" style="max-width:100%"></body>"""


class Handler(BaseHTTPRequestHandler):
    def _odpoved(self, kod, typ, telo):
        self.send_response(kod)
        self.send_header("Content-Type", typ)
        self.send_header("Content-Length", str(len(telo)))
        self.end_headers(); self.wfile.write(telo)

    def do_POST(self):
        if self.path != "/data":
            return self._odpoved(404, "text/plain", b"nenajdene")
        if TOKEN and self.headers.get("X-Token") != TOKEN:
            return self._odpoved(401, "text/plain", b"neplatny token")
        try:
            dlzka = int(self.headers.get("Content-Length", 0))
            if dlzka > 2000: raise ValueError("prilis velke telo")
            m = skontroluj(json.loads(self.rfile.read(dlzka)))
        except (ValueError, KeyError, TypeError) as e:
            return self._odpoved(400, "text/plain; charset=utf-8", f"chyba: {e}".encode())
        nove = uloz(m)
        # duplikát = už uložené, takže stanica dostane tiež 200 a nemusí opakovať
        self._odpoved(200, "text/plain", b"ulozene" if nove else b"duplikat")

    def do_GET(self):
        u = urlparse(self.path); q = parse_qs(u.query)
        if u.path == "/":
            self._odpoved(200, "text/html; charset=utf-8", STRANKA)
        elif u.path == "/graf.png":
            self._odpoved(200, "image/png", graf_png())
        elif u.path == "/data.json":
            rows = nacitaj(int(q["station"][0]) if "station" in q else None,
                           int(q.get("limit", ["100"])[0]))
            self._odpoved(200, "application/json", json.dumps(rows).encode())
        else:
            self._odpoved(404, "text/plain", b"nenajdene")


if __name__ == "__main__":
    db().close()
    print("Server beží na http://localhost:8000")
    ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
