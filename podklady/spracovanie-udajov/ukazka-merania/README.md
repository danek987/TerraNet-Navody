---
permalink: /podklady/spracovanie-udajov/ukazka-merania/
---

# Ukážka od merania po graf v TerraGuarde

[Späť na spracovanie údajov](../README.md) · [Ako funguje Google Workspace](../../google-workspace/README.md)

Stanica 1 o **10:30** odmerala vlhkosť pôdy **42,5 %**. Príklad ukazuje, ako môže celé meranie prejsť cez Apps Script a Google Tabuľky až na web v Google Sites. Údaje aj formát správy sú ukážkové.

## Cesta jedného merania

**1. Stanica pošle meranie.** Vysielač odošle správu cez LoRa. Prijímač ju môže cez Wi-Fi poslať do webovej aplikácie Apps Script. Správa obsahuje aj teplotu a vlhkosť vzduchu a napätie batérie.

```json
{"station": 1, "msg_id": 17, "time": "2026-12-07T10:30:00", "soil_moisture": 42.5, "air_temp": 21.3, "air_humidity": 55, "battery": 3.9}
```

**2. Apps Script meranie skontroluje.** Skript overí, či sú polia vyplnené, stanica 1 existuje, čas má správny tvar a hodnoty sú v dohodnutých rozsahoch. Vlhkosť pôdy 42,5 % je v rozsahu 0 až 100 %. Dvojica stanice a čísla správy (`station` 1 a `msg_id` 17) určuje, či už bolo meranie uložené.

**3. Google Tabuľky uchovajú riadok.** Ak je meranie platné a ešte v tabuľke nie je, Apps Script pridá jeden riadok do hárka **Merania**.

| Stanica | Správa | Čas merania | Vlhkosť pôdy (%) | Teplota vzduchu (°C) | Vlhkosť vzduchu (%) | Batéria (V) |
|---:|---:|---|---:|---:|---:|---:|
| 1 | 17 | 7. 12. 2026 10:30 | 42,5 | 21,3 | 55 | 3,9 |

**4. Apps Script potvrdí uloženie.** Po úspešnom zápise môže skript vrátiť odpoveď `ulozene`. Prijímač podľa nej vie, že správu už nemusí poslať znova. Pri opakovanom doručení odpoveď `duplikat` znamená, že meranie je už v tabuľke.

**5. TerraGuard zobrazí výsledok.** Na stránke **Domov** môže byť posledné meranie stanice 1 s časom a stavom batérie. Na stránke **História** ukáže vložený graf priebeh vlhkosti a tabuľka môže zobraziť aj ostatné hodnoty. Meraniu o 10:30 zodpovedá posledný bod v ukážkovom grafe.

[![Graf vlhkosti pôdy stanice 1. Posledný bod ukazuje 42,5 % o 10:30.](../priklad-graf.png)](../priklad-graf.png)

## Čo sa stane pri chybe

| Situácia | Odpoveď Apps Scriptu v tomto príklade | Čo sa zobrazí |
|---|---|---|
| Prijímač nedostal potvrdenie a pošle správu 17 zo stanice 1 znova. | `duplikat` | V tabuľke zostane jediný riadok a v grafe jediný bod. |
| Správa obsahuje vlhkosť pôdy 250 %. | Neplatná hodnota mimo rozsahu 0 až 100 %. | Meranie sa neuloží a graf sa nezmení. |
