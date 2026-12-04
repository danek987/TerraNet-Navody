---
permalink: /podklady/prenos-a-suciastky/
---

# Prenos údajov a súčiastky

[Späť na úvod TerraNetu](../../README.md)

Prebrali sme dve možnosti prenosu meraní z pozemku. **LoRa** posiela krátke správy priamo do vlastného prijímača. **Mobilná sieť** posiela správy cez modem a SIM kartu na server.

| | Priame LoRa (868 MHz) | Mobilná sieť (4G/LTE) |
|---|---|---|
| Čo je pri sonde | Doska s LoRa rádiom a anténou | Doska s 4G modemom, anténou a SIM |
| Kde končia údaje | V spoločnom prijímači, napríklad pri škole. Odtiaľ môžu ísť do notebooku alebo cez internet na server. | Na serveri dostupnom cez mobilné dáta. |
| Od čoho závisí spoj | Od vzdialenosti, terénu, prekážok a polohy oboch antén. | Od pokrytia Telekomu a od pásiem, ktoré modem na danom mieste podporuje. |
| Priebežná cena za prenos | Priamy rádiový spoj je bez poplatku. Pri vzdialenom grafe potrebuje prijímacia strana internet. | Podľa dátového balíka Telekomu. |

## Ako prenos funguje

<details markdown="block">
<summary><strong>LoRa</strong> · vysielač, prijímač a graf</summary>

[![Cesta merania cez LoRa a vetvy pri chýbajúcej alebo chybnej správe.](./schema-lora.png)](./schema-lora.png)

Príklad zostavy tvoria dve dosky **LilyGO LoRa32 T3 V1.6.1 (SX1276)** s anténami. Doska pri sonde vysiela a napájaný prijímač pri škole odovzdáva správy notebooku cez dátový micro USB kábel. Program na notebooku môže ukladať merania do databázy a zobraziť ich v lokálnom grafe. Ďalšou možnosťou je doska **Heltec WiFi LoRa 32 V3 (863–870 MHz)** s rádiom SX1262, vlastným zapojením a knižnicou. [LILYGO](https://wiki.lilygo.cc/products/t3-series/t3-lora32/) · [Heltec](https://heltec.org/project/wifi-lora-32-v3)

- **Dve vzdialené sondy** môžu mať po jednom vysielači a spoločný prijímač. Vlastné ID odlíši zdroje údajov a rozdielne časy vysielania znižujú riziko prekrytia správ. Sonda priamo pri prijímači môže byť zapojená do prijímacej dosky.
- **Chýbajúca správa** môže znamenať problém na rádiovej trase, nezhodu nastavení dosiek alebo problém s USB spojením. Ak je správa už v notebooku, príčina môže byť vo formáte správy, pri ukladaní alebo načítaní grafu.

<blockquote class="terranet-note" markdown="block">

**Priame LoRa funguje bez SIM a bez internetu.** Obe rádiá používajú zhodnú frekvenciu a nastavenia prenosu. Zvolený kanál má pravidlá pre vysielací výkon a čas vysielania. [Podmienky rádiovej prevádzky na Slovensku](https://www.teleoff.gov.sk/files/urad/odbory-oddelenia/odbor-spravy-frekvencneho-spektra/sprava-frekvencii-regulacia/vseobecne-povolenia/53552_zverejnenie_vpr-02_2022_n-srd.pdf)

</blockquote>

</details>

<details markdown="block">
<summary><strong>Mobilná sieť</strong> · 4G modem, SIM a server</summary>

[![Cesta merania cez 4G a vetvy pri výpadku siete alebo chýbajúcom potvrdení zo servera.](./schema-sim.png)](./schema-sim.png)

Príklad mobilnej stanice je **Waveshare ESP32-S3 A7670E 4G**. Má LTE Cat‑1 modem a napájanie cez 5 V USB. S anténou a aktívnou SIM môže cez mobilné dáta odoslať meranie na server pomocou HTTPS. Server ho uloží do databázy, odkiaľ ho načíta graf. Modem podporuje LTE pásma B1, B3, B5, B7, B8 a B20. [Waveshare](https://www.waveshare.com/ESP32-S3-A7670E-4G.htm)

- **Výpadok pripojenia** môže súvisieť s pokrytím, napájaním, stavom SIM alebo nastavením APN, teda prístupu na internet cez sieť operátora.
- **Chýbajúce potvrdenie zo servera** môže znamenať výpadok spojenia alebo problém pri ukladaní. Pri dočasnom výpadku môže stanica podržať meranie a poslať ho neskôr s rovnakým ID. Databáza tak vie rozoznať opakované doručenie.

### SIM karty a balíky Telekomu

| Program | Objem dát | Cena s DPH | Použitie |
|---|---:|---:|---|
| Telekom Easy | 1 GB na 30 dní | 3 € za 30 dní | Predplatená fyzická SIM pre 4G. Nová SIM stojí 5 € a obsahuje úvodný kredit 5 € s platnosťou 30 dní. Balík sa obnovuje pri dostatku kreditu. |
| M2M Universal | 100 / 200 / 500 MB mesačne | 3,06 / 3,58 / 4,10 € mesačne | 4G SIM pre zariadenia z firemnej ponuky. Dostupnosť pre školu závisí od podmienok operátora. |
| IoT Low Power S / M | 250 kB / 1 MB mesačne | 1,59 / 3,68 € mesačne | NB‑IoT pre malé objemy dát. Vyžaduje modem s podporou NB‑IoT. |

Pri **M2M Universal** cenník uvádza aktiváciu za **1,23 €** a po vyčerpaní balíka **0,5125 € za ďalší MB**. Do objemu sa počítajú prijaté aj odoslané dáta. Uvedená doska A7670E je určená pre LTE Cat‑1. Pre **IoT Low Power** by bola potrebná iná doska alebo modem. [Telekom Easy](https://www.telekom.sk/volania/easy) · [Cenník balíka Easy](https://www.telekom.sk/dcpublic/Elektronicke%20brozury%20spolocny%20cennik%20cast%20A%20-%20platny%20od%2027.10.2026.pdf#page=30) · [Cenník M2M Universal](https://www.telekom.sk/dcpublic/Cennik%20M2M%20Universal.pdf#page=1) · [Telekom IoT Low Power](https://www.telekom.sk/biznis/stredne-velke-firmy/iot-konektivita)

</details>

## Ako sa dajú možnosti porovnať pred nákupom?

| | LoRa | Mobilná sieť |
|---|---|---|
| Pred nákupom | Z mapy sa dá odhadnúť vzdialenosť, prevýšenie a prekážky na trase. Dôležité je miesto pre napájaný prijímač a anténu. | Mapa ukáže orientačné pokrytie 4G. Prvú predstavu dá aj mobil s Telekom SIM, ktorý na mieste používa 4G a načíta stránku cez mobilné dáta. |
| So zariadením | Skutočný dosah a počet doručených správ ukáže spoj medzi dvoma LoRa doskami na plánovaných miestach. | Skutočný prenos ukáže až modem s konkrétnou SIM a anténou, keď odošle správu z pozemku a server ju prijme. |

<blockquote class="terranet-note" markdown="block">

**Predbežný výber vychádza z miesta, pokrytia a ceny.** Ak je pri pozemku vhodné miesto pre prijímač a trasa vyzerá priechodne, LoRa je kandidát. Ak prijímač nie je kam dať a na mieste je dobrý signál 4G, dáva zmysel mobilný prenos. Mapa a telefón dávajú odhad. Istotu dá až krátka skúška s dostupnou alebo zapožičanou technikou. [Mapa pokrytia Telekomu](https://www.telekom.sk/mapa)

</blockquote>

## Súčiastky a orientačné ceny

Porovnanie základnej zostavy s jednou sondou. Ceny sú s DPH podľa ponúk z **2. 12. 2026**. Rozpočet počíta s vlastnými USB káblami a napájaním. Pri 4G zahŕňa fyzickú SIM Telekom Easy kúpenú v predajni. Dátové balíky a prípadný hosting sú priebežné náklady.

| Základná zostava | Položky | Bez dopravy | S dopravou súčiastok |
|---|---|---:|---:|
| **LoRa** | 2 dosky s anténami, sonda a vodiče z Techfunu | 65,20 € | **65,20 €** |
| **4G** | Doska a vodiče z Elecomu, sonda z Techfunu, Telekom Easy | 55,45 € | **62,70 €** |

<details markdown="block">
<summary><strong>Ceny jednotlivých súčiastok</strong> · príklady ponúk</summary>

Ceny sú za kus alebo sadu. Počty sú pre jednu sondu. Fyzická SIM pre 4G je uvedená pri dátových balíkoch vyššie.

| Súčiastka | LoRa / 4G | Najlacnejšie | Techfun | Elecom | Drôtik-elektro | Alza |
|---|---:|---|---|---|---|---|
| LilyGO LoRa32 T3 V1.6.1 (SX1276, 868 MHz) s anténou | 2 / — | **30,75 €** Techfun | [30,75 €](https://techfun.sk/produkt/lilygo-ttgo-lora32-t3-v1-6-1-esp32-lora-sx1276-868-915-mhz-s-oled-displejom/) | — | — | — |
| Waveshare ESP32-S3 A7670E 4G s anténou | — / 1 | **47,70 €** Elecom | — | [47,70 €](https://www.elecom.sk/esp32-s3-a7670e-4g-development-board-lte-cat-1-2g-wifi-bluetooth-telephone-call-sms-gnss-2/) | — | — |
| Kapacitná sonda na skúšku | 1 / 1 | **1,50 €** Techfun | [1,50 €](https://techfun.sk/produkt/kapacitny-senzor-vlhkosti-pody/) | — | — | — |
| Sada vodičov Dupont F–F, 20 cm | 1 / 1 | **1,25 €** Elecom | [2,20 €](https://techfun.sk/produkt/kabliky-40-kusov-20-cm/) | [1,25 €](https://www.elecom.sk/female-to-female-dupont-line-40-pin-20cm-24awg/) | [1,35 € (na vyžiadanie)](https://www.drotik-elektro.sk/arduino-platforma/835-dupont-kabel-f-f-40x-20-cm.html) | — |
| Vonkajšia krabička s priechodkou | 1 / 1 | **3,61 €** Drôtik-elektro | [7,40 € krabička](https://techfun.sk/produkt/emos-rozvodna-krabica-sez-acidur-6455-11p-ip67-4x-pg16-so-svorkami/) + [0,18–0,95 € priechodka](https://techfun.sk/produkt/prechodky-pre-kable-cierne-rozne-velkosti-ip68/) | — | [3,35 € krabička](https://www.drotik-elektro.sk/arduino-platforma/1442-plastova-priemyselna-krabicka-ip65.html) + [0,26 € PG7](https://www.drotik-elektro.sk/arduino-platforma/121741-pg7-kablova-vodotesna-prichytka-3-6-5-mm-seda.html) | — |
| USB powerbanka, 10 000 mAh | 1 / 1 | **15,99 €** Alza | [cca 19 €](https://techfun.sk/produkt/emos-powerbanka-betaq-10-000-20-000-mah-225-w-cierna/) | — | — | [15,99 €](https://m.alza.sk/alzapower-onyx-gen2-10000-mah-power-delivery-22-5-w-cierna-d12907561.htm) |

- **Pripojenie sondy.** Pri výbere rozhoduje napájacie napätie, rozsah signálu a voľný analógový vstup dosky. LilyGO môže vyžadovať prispájkovanie dodanej pinovej lišty. [Meranie pôdy](../meranie-pody/README.md) · [LILYGO](https://wiki.lilygo.cc/products/t3-series/t3-lora32/)
- **Napájanie a kryt.** Výdrž závisí od odberu celej stanice a intervalu meraní. Niektoré powerbanky sa pri malom odbere vypnú. Veľkosť krytu závisí od rozmerov dosky, konektorov a ohybu kábla. Priechodka PG7 z tabuľky tesní kábel s priemerom 3–6,5 mm. Pre dlhodobé nasadenie koncept TerraGuard ráta s krytím aspoň IP66, utesnenými priechodkami a solárnym napájaním s batériou. [Koncept TerraGuard](../terraguard-projektova-dokumentacia.docx)

</details>

<details markdown="block">
<summary><strong>Cena zostavy do terénu</strong> · kryt, napájanie a doprava</summary>

| Zostava s jednou sondou | Kde sú položky dostupné | Spolu s uvedenou dopravou |
|---|---|---:|
| LoRa, jedna objednávka | Všetko z Techfunu | cca 91,78–92,55 € |
| LoRa, dva obchody | Súčiastky z Techfunu, powerbanka z Alzy do AlzaBoxu | cca 90,62–91,39 € |
| LoRa, lacnejší kryt | Dosky, sonda a vodiče z Techfunu, kryt a priechodka z Drôtik-elektro, powerbanka z Alzy | 86,65 € + doprava Drôtik-elektro |
| 4G, zoskupený nákup | Doska a vodiče z Elecomu, sonda, kryt, priechodka a powerbanka z Techfunu, Easy v predajni Telekomu | cca 89,28–90,05 € |
| 4G, lacnejší kryt | Doska a vodiče z Elecomu, sonda z Techfunu, kryt a priechodka z Drôtik-elektro, powerbanka z Alzy, Easy v predajni Telekomu | 84,15 € + doprava Drôtik-elektro |

Pri LoRa stojí druhá sonda pri prijímači od **1,50 €**. Druhý vzdialený vysielač stojí **32,25 €** za dosku a sondu. Samostatný vonkajší uzol potrebuje aj vlastné napájanie a kryt.

| Obchod | Výdajné miesto alebo box | Kuriér na adresu |
|---|---|---|
| [Techfun](https://techfun.sk/sposob-platby-a-dorucenia/) | GLS ParcelShop 2,75 €, Packeta 2,99 €. Obe možnosti zdarma nad 50 €. | GLS 3,95 €, zdarma nad 80 € |
| [Elecom](https://www.elecom.sk/doprava-a-platba/) | Packeta 4,50 €, zdarma nad 50 € | DPD 4,50 €, zdarma nad 50 € |
| [Drôtik-elektro](https://www.drotik-elektro.sk/doprava-tovaru.htm) | Packeta alebo GLS ParcelShop/ParcelBox. Cenu treba overiť v košíku. | Cena v košíku |
| [Alza](https://www.alza.sk/dorucenie) | AlzaBox od 1,85 € pri platbe vopred | Štandardne 3,58 € |

</details>
