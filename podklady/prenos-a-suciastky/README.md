---
permalink: /podklady/prenos-a-suciastky/
---

# Prenos údajov a súčiastky

[Späť na úvod TerraNetu](../../README.md) · **Daniel**

TerraNet má dostať meranie vlhkosti pôdy zo stanice na pozemku do počítača alebo na server. Pre prototyp porovnávame priamy rádiový spoj LoRa a prenos cez mobilnú sieť 4G so SIM kartou.

## Blokové schémy

### A. Priamy spoj LoRa (868 MHz)

![Pôdna sonda je pripojená k vysielaču LoRa. Druhá doska LoRa prijíma správy a cez USB ich posiela do notebooku.](./schema-lora.png)

Na prvý test použijeme dve dosky LilyGO LoRa32 a jednu sondu. Vysielač číta sondu a prijímač zapisuje správy cez USB do notebooku. Ak majú podľa zápisu merať obe stanice, k prijímacej doske pridáme druhú sondu a v zázname odlíšime merania podľa ID stanice. Podklady uvádzajú aj dosku Heltec LoRa 32 V3 v pásme 868 MHz. [Zápis zo stretnutia](../../stretnutia/README.md#stretnutie-24112026) · [Podklad k prenosu](../Projekt%20%281%29%20%281%29.docx) · [Dokumentácia LILYGO](https://wiki.lilygo.cc/products/t3-series/t3-lora32/)

### B. Mobilná sieť 4G so SIM kartou

![Pôdna sonda je pripojená k ESP32 s 4G modemom a SIM kartou. Stanica posiela správy cez sieť operátora na server.](./schema-sim.png)

Jedna doska ESP32 so zabudovaným LTE modemom a dátovou nanoSIM posiela údaje na skúšobný server, napríklad cez HTTPS. Adresu príjmu a formát správy dohodneme s [Daniilom](../spracovanie-udajov/README.md). [Dokumentácia Waveshare](https://docs.waveshare.com/ESP32-S3-A7670E-4G)

## Porovnanie variantov

| | LoRa 868 MHz | 4G so SIM |
|---|---|---|
| Kedy sa hodí | Prijímač vieme umiestniť v dosahu pozemku, napríklad pri škole. | Údaje potrebujeme na diaľku a na pozemku je spoľahlivý signál 4G. |
| Čo potrebuje | Dve dosky s anténami. Na lokálny záznam stačí notebook. | Jednu dosku s LTE modemom, aktívne dáta a dostupný server. |
| Čo overíme | Úspešnosť prenosu na reálnej trase. Terén, prekážky a výška antén sa líšia podľa miesta. | Pokrytie podľa mapy a doručenie správ zo samotného modemu priamo na pozemku. |
| Poplatok za prenos | 0 € pri priamom spoji. | Približne 2–2,50 € za 30 dní a 1 GB podľa spôsobu platby a podmienok programu. |

Na lokálnu ukážku navrhujeme začať s LoRa. Pre vzdialený príjem vyberieme mobilnú sieť podľa pokrytia a požiadaviek na napájanie. [Mapa pokrytia 4ka](https://www.4ka.sk/podpora/mapa-pokrytia/) · [Mapa pokrytia O2](https://www.o2.sk/podpora/siet-a-pokrytie/) · [Dátový balík 4ka GIGA](https://www.4ka.sk/giga-s-obnovou/)

### NB‑IoT z tímových podkladov

NB‑IoT je možnosť pre batériovú stanicu, ktorá posiela malé množstvo dát. Telekom uvádza balík IoT Low Power S s 250 kB za **1,59 € mesačne s DPH**. Cenová tabuľka nižšie počíta s **LTE Cat‑1 a kartou 4ka**. Ak tím vyberie NB‑IoT, pred nákupom overíme pokrytie na pozemku, možnosť aktivácie programu pre školu a objem dát vrátane réžie prenosu. Naceníme dosku s modemom podporujúcim NB‑IoT. [Tímový podklad](../Projekt%20%281%29%20%281%29.docx) · [Telekom IoT Low Power](https://www.telekom.sk/biznis/stredne-velke-firmy/iot-konektivita)

## Súčiastky a orientačný rozpočet

Ceny s DPH z 2. 12. 2026 za kus alebo sadu. Stĺpec **Najlacnejšie** porovnáva uvedené ponuky bez dopravy. Pri výpočte objednávok nižšie sa doprava účtuje raz za obchod. Notebook a USB káble použijeme vlastné.

| Súčiastka | LoRa / 4G | Najlacnejšie | Techfun | Elecom | Drôtik-elektro | Alza | 4ka |
|---|---:|---|---|---|---|---|---|
| LilyGO LoRa32 T3 V1.6.1 (SX1276, 868 MHz) s anténou | 2 / — | **30,75 €** Techfun | [30,75 €](https://techfun.sk/produkt/lilygo-ttgo-lora32-t3-v1-6-1-esp32-lora-sx1276-868-915-mhz-s-oled-displejom/) | — | — | — | — |
| Waveshare ESP32-S3 A7670E 4G s anténou | — / 1 | **47,70 €** Elecom | — | [47,70 €](https://www.elecom.sk/esp32-s3-a7670e-4g-development-board-lte-cat-1-2g-wifi-bluetooth-telephone-call-sms-gnss-2/) | — | — | — |
| Kapacitná sonda na skúšku | 1 / 1 | **1,50 €** Techfun | [1,50 €](https://techfun.sk/produkt/kapacitny-senzor-vlhkosti-pody/) | — | — | — | — |
| Sada vodičov Dupont F–F, 20 cm | 1 / 1 | **1,25 €** Elecom | [2,20 €](https://techfun.sk/produkt/kabliky-40-kusov-20-cm/) | [1,25 €](https://www.elecom.sk/female-to-female-dupont-line-40-pin-20cm-24awg/) | [cca 1,35 €](https://www.drotik-elektro.sk/arduino-platforma/835-dupont-kabel-f-f-40x-20-cm.html) | — | — |
| Vonkajšia krabička s priechodkou | 1 / 1 | **3,61 €** Drôtik-elektro | [7,40 € krabička](https://techfun.sk/produkt/emos-rozvodna-krabica-sez-acidur-6455-11p-ip67-4x-pg16-so-svorkami/) + [0,18–0,95 € priechodka](https://techfun.sk/produkt/prechodky-pre-kable-cierne-rozne-velkosti-ip68/) | — | [3,35 € krabička](https://www.drotik-elektro.sk/arduino-platforma/1442-plastova-priemyselna-krabicka-ip65.html) + [0,26 € PG7](https://www.drotik-elektro.sk/arduino-platforma/121741-pg7-kablova-vodotesna-prichytka-3-6-5-mm-seda.html) | — | — |
| USB powerbanka, 10 000 mAh | 1 / 1 | **15,99 €** Alza | [cca 19 €](https://techfun.sk/produkt/emos-powerbanka-betaq-10-000-20-000-mah-225-w-cierna/) | — | — | [15,99 €](https://m.alza.sk/alzapower-onyx-gen2-10000-mah-power-delivery-22-5-w-cierna-d12907561.htm) | — |
| Štartovacia SIM karta | — / 1 | **4 €** 4ka | — | — | — | — | [4 €](https://www.4ka.sk/pausaly/mobilne-sluzby/4ka-sim-karta/) |

Rozpočet je na krátku skúšku s jednou sondou na variant. Ak budú pri LoRa merať obe stanice, samotná druhá skúšobná sonda pridá **1,50 €**. Napájanie a kryt druhej stanice závisia od jej umiestnenia.

Lacnejšiu krabičku IP65 použijeme pri krátkej skúške v suchu. Pre dlhodobé nasadenie TerraGuard navrhuje krytie **aspoň IP66**, utesnené priechodky a solárne napájanie s batériou. Pri krabičke z Techfunu je v rozpočte samostatná priechodka pre tenší kábel sondy. Finálnu sondu a jej kalibráciu zladíme s Arturom. [Koncept TerraGuard](../terraguard-projektova-dokumentacia.docx) · [Návrh zemnej sondy a kalibrácie](../zemny-senzor-parametrov-pody.pdf) · [Meranie pôdy](../meranie-pody/README.md)

### Doprava na Slovensko

| Obchod | Výdajné miesto alebo box | Kuriér na adresu |
|---|---|---|
| [Techfun](https://techfun.sk/sposob-platby-a-dorucenia/) | GLS ParcelShop 2,75 €, Packeta 2,99 €. Obe možnosti zdarma nad 50 €. | GLS 3,95 €, zdarma nad 80 € |
| [Elecom](https://www.elecom.sk/doprava-a-platba/) | Packeta 4,50 €, zdarma nad 50 € | DPD 4,50 €, zdarma nad 50 € |
| [Drôtik-elektro](https://www.drotik-elektro.sk/doprava-tovaru.htm) | Packeta alebo Balíkovo. Cenu treba overiť v košíku. | Cena v košíku |
| [Alza](https://www.alza.sk/dorucenie) | AlzaBox od 1,85 € pri platbe vopred | Štandardne 3,58 € |
| [4ka](https://www.4ka.sk/vyhody-eshopu/) | — | Doručenie SIM zdarma |

### Koľko stojí celý nákup

Rátame s doručením na výdajné miesto, kde je dostupné, a platbou vopred. Priebežný dátový balík pri 4G je navyše.

| Variant | Kde objednať | Spolu s dopravou |
|---|---|---:|
| **LoRa · jedna objednávka** | Všetko z Techfunu. Doprava zdarma. | **cca 91,78–92,55 €** |
| **LoRa · dva obchody** | Súčiastky z Techfunu, powerbanka z Alzy do AlzaBoxu. | **cca 90,62–91,39 €** |
| **LoRa · lacnejšia krabička** | Dosky, sonda a vodiče z Techfunu, krabička a priechodka z Drôtik-elektro, powerbanka z Alzy. | **86,65 € + doprava Drôtik-elektro** |
| **4G · zoskupený nákup** | Doska a vodiče z Elecomu, sonda, kryt, priechodka a powerbanka z Techfunu, SIM z 4ky. | **cca 88,28–89,05 €** |
| **4G · lacnejšie položky** | Doska a vodiče z Elecomu, sonda z Techfunu, kryt a priechodka z Drôtik-elektro, powerbanka z Alzy, SIM z 4ky. | **83,15 € + doprava Drôtik-elektro** |

Pri LoRa sa tri obchody oplatia oproti dvom, ak je doprava z Drôtik-elektro **pod 3,97 €**. Vlastná powerbanka zníži cenu o jej cenu a pri samostatnej objednávke z Alzy ušetrí aj dopravu.

## Prvý test prenosu

1. **Overíme príjem na stole.** Najprv odošleme pár správ s poradovým číslom a pevnou hodnotou. LoRa správu skontrolujeme v sériovom monitore na notebooku a 4G správu v zázname na skúšobnom serveri.
2. **LoRa v teréne.** Prijímač necháme v plánovanom mieste. Z 50 m, 100 m a z plánovanej polohy sondy pošleme po 20 očíslovaných správ. Zaznamenáme prekážky, výšku antén a počet jedinečných prijatých správ. Na oboch doskách použijeme rovnaké nastavenia rádia v pásme 868 MHz. Medzi správami dodržíme odstup podľa povolenej doby vysielania pre zvolený kanál.
3. **4G v teréne.** Na plánovanom mieste sondy overíme mapu pokrytia a prihlásenie modemu do LTE. Cez mobilné dáta pošleme 20 očíslovaných správ a ich príjem overíme na serveri.
4. **Vyhodnotíme pokus.** Predbežný cieľ je aspoň 19 z 20 jedinečných správ (95 %) z plánovaného miesta sondy. Potom pripojíme sondu a skontrolujeme, že dorazia aj jej hodnoty zo suchej a navlhčenej pôdy. Presnosť merania overíme samostatnou kalibráciou.

| Variant a miesto | Vzdialenosť alebo operátor | Podmienky | Odoslané | Prijaté | Úspešnosť |
|---|---|---|---:|---:|---:|
| | | | | | |
