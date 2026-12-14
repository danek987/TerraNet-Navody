---
permalink: /podklady/spracovanie-udajov/ukazka-merania/
---

# Ukážka od merania po graf

[Späť na spracovanie údajov](../README.md)

Stanica 1 o 10:30 odmerala vlhkosť pôdy 42,5 %. Takto sa jej meranie dostane na server a do grafu na webe. Ukážka používa možnosť so serverom a databázou, pretože tá zobrazuje graf na webovej stránke.

## Cesta jedného merania

**1. Stanica pošle meranie.** Odošle ho na adresu servera ako `POST /data`:

```json
{"station": 1, "msg_id": 17, "time": "2026-12-07T10:30:00", "soil_moisture": 42.5, "air_temp": 21.3, "air_humidity": 55, "battery": 3.9}
```

**2. Server meranie skontroluje.** Všetky polia sú vyplnené, stanica 1 existuje, vlhkosť 42,5 % je v rozsahu 0 – 100 a dvojica `station` 1 + `msg_id` 17 ešte v databáze nie je.

**3. Server meranie uloží.** V tabuľke `merania` pribudne jeden riadok:

| station | msg_id | time | soil_moisture | air_temp | air_humidity | battery |
|---:|---:|---|---:|---:|---:|---:|
| 1 | 17 | 2026-12-07T10:30:00 | 42,5 | 21,3 | 55 | 3,9 |

**4. Server odpovie `200 ulozene`.** Stanica vie, že meranie je v databáze, a môže ho zmazať zo svojej pamäte.

**5. Meranie sa zobrazí v grafe.** Prehliadač otvorí stránku servera, ktorá si vypýta `/graf.png`. Server načíta uložené merania z databázy a nakreslí ich. Nové meranie je posledný bod čiary stanice 1.

[![Graf vlhkosti pôdy stanice 1. Posledný bod zodpovedá novému meraniu s msg_id 17.](../priklad-graf.png)](../priklad-graf.png)

Predchádzajúce štyri body v grafe sú ukážkové hodnoty. Pri CSV je postup rovnaký, len sa v kroku 3 pridá riadok do súboru `data.csv` a graf nakreslí skript `graf_csv.py`.

## Čo sa stane pri chybe

| Situácia | Odpoveď servera | Graf |
|---|---|---|
| Stanica nedostala odpoveď a pošle to isté meranie znova (`msg_id` 17). | `200 duplikat` | Bez zmeny, meranie je v databáze iba raz. |
| Senzor pošle vlhkosť 250 %. | `400` s textom `soil_moisture=250.0 mimo rozsahu 0..100` | Bez zmeny, meranie sa neuloží. |

Formát merania, kontrolu a spustenie servera popisuje stránka [Spracovanie údajov zo senzorov](../README.md).