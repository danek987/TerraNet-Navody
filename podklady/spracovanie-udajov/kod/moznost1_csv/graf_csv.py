"""Možnosť 1: načíta data.csv a nakreslí graf (vlhkosť pôdy + teplota vzduchu)."""
import csv
from collections import defaultdict
from datetime import datetime
import matplotlib
matplotlib.use("Agg")                       # kreslenie do súboru, nie do okna
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

ma = defaultdict(lambda: defaultdict(list))  # ma[pole][stanica] = [(cas, hodnota)]
with open("data.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        t = datetime.fromisoformat(r["time"])
        for pole in ("soil_moisture", "air_temp"):
            ma[pole][r["station"]].append((t, float(r[pole])))

fig, osi = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
for ax, pole, nazov in zip(osi, ("soil_moisture", "air_temp"),
                           ("Vlhkosť pôdy [%]", "Teplota vzduchu [°C]")):
    for st, body in sorted(ma[pole].items()):
        ax.plot(*zip(*body), label=f"Stanica {st}")
    ax.set_ylabel(nazov)
    ax.grid(alpha=0.3)
    ax.legend(loc="upper right")
osi[-1].xaxis.set_major_formatter(mdates.DateFormatter("%d.%m. %H:%M"))
fig.autofmt_xdate()
osi[0].set_title("TerraNet – merania zo staníc")
fig.tight_layout()
fig.savefig("graf_csv.png", dpi=120)
print("Graf uložený: graf_csv.png")
