---
permalink: /podklady/spracovanie-udajov/
---

# Spracovanie údajov zo senzorov

[Späť na podklady](../README.md) · [Úvod TerraNetu](../../README.md)

Prijaté meranie treba skontrolovať, uložiť a zobraziť v grafe. Ukážeme dva jednoduché spôsoby. **CSV súbor** na notebooku zodpovedá ceste cez LoRa a **databáza SQLite** na serveri ceste cez mobilnú sieť. Oba používajú rovnaký formát merania a rovnakú kontrolu, takže sa dajú neskôr vymeniť alebo kombinovať. Nadväzuje na stránku [Prenos údajov a súčiastky](../prenos-a-suciastky/README.md).

<nav class="terranet-nav" aria-label="Časti podkladu">
  <ul>
    <li><a href="#cesta-merania">Cesta merania</a></li>
    <li><a href="#format-spravy">Formát správy</a></li>
    <li><a href="#ukladanie">Kontrola a uloženie</a></li>
    <li><a href="#vykreslenie">Graf</a></li>
  </ul>
</nav>

| | CSV súbor na notebooku | Databáza SQLite na serveri |
|---|---|---|
| Pri ktorej ceste | LoRa: prijímač je cez USB pripojený k notebooku. | Mobilná sieť: stanica posiela meranie na server. |
| Ako údaje prídu | Prijímacia doska vypíše každé meranie ako jeden riadok JSON. Program na notebooku ho prečíta. | Stanica pošle meranie vo formáte JSON na adresu servera. |
| Kde sa ukladajú | Súbor `data.csv`, ktorý otvoríš aj v Exceli. | Súbor `merania.db`. |
| Ako vznikne graf | Skript nakreslí graf z `data.csv`. | Server zobrazí graf na webovej stránke. |
| Čo musí bežať | Program pri prijímači. | Server, napríklad na Raspberry Pi, školskom počítači alebo hostingu. |

[Ukážka od merania po graf](ukazka-merania/README.md)

<a id="cesta-merania"></a>

## Ako spracovanie funguje

[![Cesta prijatého merania cez kontrolu údajov a duplikátov do uloženia a grafu.](./schema-spracovanie.png)](./schema-spracovanie.png)

Kontrola a uloženie sú pri oboch možnostiach rovnaké. Neplatné meranie sa zahodí aj s dôvodom. Opakované doručenie už uloženého merania sa nezapíše druhýkrát. Na konci treba overiť, že sa meranie v grafe naozaj zobrazilo.

<a id="format-spravy"></a>

## Čo obsahuje jedno meranie

```json
{"station": 1, "msg_id": 17, "time": "2026-12-07T10:30:00", "soil_moisture": 42.5, "air_temp": 21.3, "air_humidity": 55, "battery": 3.9}
```

| Pole | Význam | Povolený rozsah |
|---|---|---|
| `station` | Číslo stanice, teda vlastné ID zdroja údajov. | 1, 2, 3 |
| `msg_id` | Poradové číslo merania danej stanice. | celé číslo od 0 |
| `time` | Čas merania. Nepovinné, ak chýba, doplní ho prijímač. | ISO 8601 |
| `soil_moisture` | Vlhkosť pôdy v %. | 0 – 100 |
| `air_temp` | Teplota vzduchu v °C. | -40 – 60 |
| `air_humidity` | Vlhkosť vzduchu v %. | 0 – 100 |
| `battery` | Napätie batérie vo V. | 2,5 – 4,3 |

Polia a rozsahy sú príklad. Skutočný zoznam závisí od senzorov na stanici, pozri [Meranie pôdy](../meranie-pody/README.md).

<blockquote class="terranet-note" markdown="block">

**Dvojica `station` + `msg_id` určuje meranie.** Ak stanica nedostane potvrdenie, pošle to isté meranie znova s rovnakým `msg_id` a databáza ho rozpozná ako duplikát. Samotný čas na to nestačí, lebo stanica bez hodín ho nemá a čas doplnený prijímačom by sa pri opakovaní zmenil. `msg_id` sa musí uchovať aj po vypnutí stanice. Inak by sa po reštarte začalo od 0 a nové merania by sa mylne zahodili ako duplikáty.

</blockquote>

<a id="ukladanie"></a>

## Ako údaje skontrolovať a uložiť

- **Kontrola.** Funkcia `skontroluj()` v súbore `meranie.py` overí, že nechýba žiadne pole, stanica existuje, `msg_id` a čas majú správny tvar a hodnoty sú v povolenom rozsahu.
- **Duplikáty.** Meranie s rovnakou dvojicou `station` + `msg_id` sa neuloží znova. V databáze to zaistí kľúč tabuľky.
- **Zahodené merania.** Program vypíše dôvod, aby sa dala nájsť chyba vo formáte, v čísle stanice alebo v senzore.

<a id="vykreslenie"></a>

## Ako údaje zobraziť v grafe

- **CSV.** Skript `graf_csv.py` načíta `data.csv` a uloží obrázok s grafom vlhkosti pôdy a teploty vzduchu pre všetky stanice.
- **Server.** Adresa `/graf.png` vráti graf vlhkosti pôdy za posledných 24 hodín. Stránka `/` ho zobrazí v prehliadači.

Graf slúži aj ako kontrola. Ak sa meranie neukázalo, príčina môže byť v prenose, vo formáte správy, pri ukladaní alebo pri načítaní grafu.

## Príklad: cesta jedného merania

Stanica 1 o 10:30 odmerala vlhkosť pôdy 42,5 %. Takto sa jej meranie dostane na server a do grafu na webe.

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

[![Graf vlhkosti pôdy stanice 1. Posledný bod zodpovedá novému meraniu s msg_id 17.](./priklad-graf.png)](./priklad-graf.png)

Predchádzajúce štyri body v grafe sú ukážkové hodnoty. Pri CSV je postup rovnaký, len sa v kroku 3 pridá riadok do súboru `data.csv` a graf nakreslí skript `graf_csv.py`.

**Čo sa stane pri chybe:**

| Situácia | Odpoveď servera | Graf |
|---|---|---|
| Stanica nedostala odpoveď a pošle to isté meranie znova (`msg_id` 17). | `200 duplikat` | Bez zmeny, meranie je v databáze iba raz. |
| Senzor pošle vlhkosť 250 %. | `400` s textom `soil_moisture=250.0 mimo rozsahu 0..100` | Bez zmeny, meranie sa neuloží. |

<details markdown="block">
<summary><strong>CSV súbor a čítanie z USB</strong> · LoRa prijímač a notebook</summary>

Prijímacia doska vypíše každé prijaté meranie ako jeden riadok JSON, napríklad cez `Serial.println`. Program riadok prečíta, skontroluje a uloží. Riadky, ktoré nezačínajú znakom `{`, teda ladiace výpisy dosky, preskočí.

Potrebné je Python 3.9+ a knižnice `pyserial` a `matplotlib`:

```
pip install pyserial matplotlib
cd kod/moznost1_csv
python3 prijem_seriova.py COM3            # Windows
python3 prijem_seriova.py /dev/ttyUSB0    # Linux
python3 graf_csv.py                       # nakreslí graf z data.csv
```

Program vypisuje `ulozene`, `duplikat` alebo `chyba` pri každom riadku. Pri ukladaní sa súbor `data.csv` vytvorí aj s hlavičkou.

Súbory: [`meranie.py`](./kod/moznost1_csv/meranie.py) (kontrola), [`ulozit_csv.py`](./kod/moznost1_csv/ulozit_csv.py) (zápis a duplikáty), [`prijem_seriova.py`](./kod/moznost1_csv/prijem_seriova.py) (čítanie z USB), [`graf_csv.py`](./kod/moznost1_csv/graf_csv.py) (graf).

**Výhody:** málo kódu a súbor otvoríš všade. **Nevýhody:** pri veľkom počte meraní je pomalší a notebook pri prijímači musí bežať.

</details>

<details markdown="block">
<summary><strong>Databáza SQLite a server</strong> · mobilná sieť a graf na webe</summary>

Server prijíma merania cez HTTP, skontroluje ich a uloží do databázy. Používa len štandardnú knižnicu Pythonu a `matplotlib`:

```
pip install matplotlib
cd kod/moznost2_sqlite_server
python3 server.py
```

Server beží na porte 8000. Graf sa zobrazí na `http://localhost:8000`.

| Adresa | Čo robí |
|---|---|
| `POST /data` | Uloží meranie vo formáte JSON. |
| `GET /` | Stránka s grafom. |
| `GET /graf.png` | Graf za posledných 24 hodín. |
| `GET /data.json?station=1&limit=10` | Posledné merania ako JSON. |

**Odpovede servera a čo robí stanica**

| Odpoveď | Význam | Stanica |
|---|---|---|
| `200 ulozene` | Meranie je uložené. | Zmaže ho z pamäte. |
| `200 duplikat` | Meranie už bolo uložené skôr. | Zmaže ho z pamäte, opakovať netreba. |
| `400` | Meranie je neplatné, dôvod je v texte odpovede. | Neopakuje, chyba je v údajoch alebo v kóde. |
| `401` | Chýba token alebo je zlý. | Neopakuje, treba skontrolovať nastavenie. |
| Výpadok alebo bez odpovede | Meranie nemusí byť uložené. | Podrží ho a pošle neskôr s rovnakým `msg_id`. |

Súbory: [`meranie.py`](./kod/moznost2_sqlite_server/meranie.py) (kontrola) a [`server.py`](./kod/moznost2_sqlite_server/server.py) (príjem, databáza a graf).

<blockquote class="terranet-note" markdown="block">

**Cez internet treba HTTPS a token.** Server v ukážke beží cez HTTP, čo stačí v jednej sieti, no údaje sa posielajú nešifrovane. Pre mobilnú stanicu je potrebné dať server za šifrované spojenie, napríklad cez reverzný proxy Caddy alebo nginx s certifikátom Let's Encrypt, alebo použiť hosting s HTTPS. Server spustený ako `TERRANET_TOKEN=heslo python3 server.py` vyžaduje v každej požiadavke hlavičku `X-Token` a bez nej vráti `401`. Token bez HTTPS sa dá z prenosu prečítať, preto sa používajú spolu.

</blockquote>

**Výhody:** jedna adresa pre všetky stanice, kontrola duplikátov a údaje sa dajú čítať aj z aplikácie. **Nevýhody:** server musí bežať a treba ho zabezpečiť.

</details>