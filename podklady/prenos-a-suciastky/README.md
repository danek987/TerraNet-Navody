---
permalink: /podklady/prenos-a-suciastky/
---

# Prenos údajov a súčiastky

[Späť na úvod TerraNetu](../../README.md) · **Daniel**

<blockquote class="terranet-note" markdown="block">

**Cieľ prvého prototypu** je dostať jedno reálne meranie vlhkosti pôdy zo sondy až do grafu. Na stole si najprv overíme, že prejde skúšobná správa. Potom pripojíme sondu a skúsime to na plánovanom mieste.

</blockquote>

## Ktorý prenos sa nám hodí?

| Otázka | A. Priame LoRa v pásme 868 MHz | B. Mobilná sieť 4G so SIM |
|---|---|---|
| Kedy dáva zmysel? | Pri škole vieme umiestniť napájaný prijímač a zo sondy k nemu prejde rádiová správa. | Pri pozemku nemáme kam dať prijímač a modem na mieste spoľahlivo odošle dáta. |
| Ako sa údaje dostanú do grafu? | Doska pri sonde pošle správu do prijímača. Notebook ju cez USB prečíta a odovzdá programu, ktorý napĺňa databázu a graf. Graf môže bežať lokálne. | Stanica pošle správu cez mobilnú sieť na server. Server ju uloží do databázy a z nej ju načíta graf. |
| Čo rozhodne v teréne? | Výsledok skúšky na trase medzi sondou a prijímačom. Dosah ovplyvňuje terén, prekážky a výška antén. | Výsledok skúšky s konkrétnym modemom a SIM na mieste sondy. Mapa pomôže vybrať operátora. |
| Koľko stojí prenos? | Za priamy rádiový spoj neplatíme. Ak chceme graf na internete, pripojenie potrebuje prijímacia strana. | SIM stojí 4 € v 4ke alebo 5 € v Telekome. Dátový balík a prípadný hosting závisia od zvoleného riešenia. |

Zápis z 24. 11. uvádza **dva senzory cez LoRa alebo jedno zariadenie so SIM**. Na prvú ukážku navrhujem LoRa s jednou sondou, ak máme kam dať prijímač. Ak majú obe sondy merať na rôznych miestach v teréne, rátajme s dvoma vysielačmi a spoločným prijímačom. V januári si potvrdíme, čo z toho má byť na februárovej prezentácii. [Záznamy zo stretnutí](../../stretnutia/README.md)

## Schémy a postup

<details markdown="block">
<summary><strong>A. LoRa</strong> · od sondy cez prijímač do grafu</summary>

[![LoRa. Sonda a vysielač pošlú správu do prijímača. Notebook ju overí a uloží do grafu. Ak správa chýba, kontrolujeme rádio a trasu. Ak je chybná, kontrolujeme formát.](./schema-lora.png)](./schema-lora.png)

**Na prvý test** použijeme dve dosky LilyGO LoRa32 T3 V1.6.1 so SX1276 a anténami. Prvá číta sondu a vysiela, druhá počúva a cez dátový micro USB kábel posiela správy do notebooku. Prijímač musí počas merania zostať zapnutý. Tím navrhol aj Heltec WiFi LoRa 32 V3 (863–870 MHz). Používa rádio SX1262, takže pri zmene dosky treba použiť jej zapojenie a príklad programu. Na prvý pokus je jednoduchšie použiť rovnaké dosky. [LILYGO](https://wiki.lilygo.cc/products/t3-series/t3-lora32/) · [Heltec](https://heltec.org/project/wifi-lora-32-v3) · [Tímový podklad](../Projekt%20%281%29%20%281%29.docx)

- **Na notebooku nevidíme správu.** Najprv skontrolujeme USB port a sériový výpis prijímača. Ak prijímač beží, ale nehlási rádiový príjem, skontrolujeme obe antény a zhodu frekvencie aj nastavení rádia. Ak spoj funguje vedľa seba a zlyhá v teréne, skúsime vyššiu polohu antén alebo bližší prijímač a trasu premeriame.
- **Správu vidíme, ale do grafu neprešla.** Porovnáme ID stanice, poradové číslo a jednotku s dohodnutým formátom. Ak ich program načíta, skontrolujeme zápis do databázy a načítanie do grafu. Sériový monitor je iba kontrolný bod.
- **Dve meracie miesta.** Ak druhá sonda meria pri prijímači, pripojíme ju k nemu a zapíšeme čítanie s vlastným ID. Pri dvoch vzdialených sondách má každý vysielač vlastné ID. Na prvý spoločný pokus im dáme rozdielne časy vysielania, aby sa pakety čo najmenej prekrývali.

<blockquote class="terranet-note" markdown="block">

**Priame LoRa funguje bez SIM a bez internetu.** Obe dosky komunikujú priamo. LoRaWAN je sieťový protokol cez brány a sieťový server, ktorý by mal zmysel posúdiť, keby sme chceli viac uzlov alebo mali dostupnú bránu. Pred vysielaním pripojíme antény a pre zvolený kanál overíme povolený výkon aj podiel času, počas ktorého smie rádio vysielať. [Podmienky rádiovej prevádzky na Slovensku](https://www.teleoff.gov.sk/files/urad/odbory-oddelenia/odbor-spravy-frekvencneho-spektra/sprava-frekvencii-regulacia/vseobecne-povolenia/53552_zverejnenie_vpr-02_2022_n-srd.pdf)

</blockquote>

</details>

<details markdown="block">
<summary><strong>B. 4G so SIM</strong> · prihlásenie do siete a potvrdenie zo servera</summary>

[![4G. Po odčítaní sondy sa modem prihlási do siete. Ak spoj funguje, odošle meranie na server. Keď server potvrdí uloženie, záznam môžeme zobraziť v grafe. Výpadok siete a odmietnutie správy sa riešia samostatne.](./schema-sim.png)](./schema-sim.png)

**Kandidátom je Waveshare ESP32-S3 A7670E 4G.** Doska má LTE Cat‑1 modem a napájanie cez 5 V USB. Pred skúškou pripravíme aktívnu SIM s dátami, pripojíme LTE anténu a overíme prístup k serveru cez mobilné dáta. Modem podporuje LTE pásma B1, B3, B5, B7, B8 a B20. Pokrytie závisí aj od toho, ktoré pásmo operátor v danom mieste používa. [Waveshare](https://www.waveshare.com/ESP32-S3-A7670E-4G.htm) · [Mapa pokrytia 4ka](https://www.4ka.sk/podpora/mapa-pokrytia/) · [Mapa pokrytia Telekomu](https://www.telekom.sk/mapa) · [Mapa pokrytia operátorov](https://mapypokrytia.teleoff.gov.sk/)

- **Modem sa neprihlási alebo nemá dáta.** Najprv skontrolujeme anténu, napájanie, aktiváciu SIM a PIN. Ak je modem v sieti, ale dáta nejdú, skontrolujeme dátový balík a APN, teda nastavenie prístupu na internet od operátora. Pri slabom signáli skúsime inú polohu antény alebo inú SIM.
- **Dáta fungujú, server odpoveď nedal.** Skontrolujeme adresu, dostupnosť servera z mobilnej siete a nastavenie HTTPS. Pri dočasnom výpadku navrhujem nechať meranie medzi neodoslanými a skúsiť ho neskôr s rovnakým ID záznamu. Ak server oznámi chybný formát, opravíme príčinu pred ďalším pokusom.
- **Server meranie prijal.** Na skúške overíme, že konkrétne ID je v databáze a hodnotu vidno v grafe. S Daniilom dohodneme, ako server potvrdí uloženie a ako rozpozná opakované doručenie jednej správy.

<blockquote class="terranet-note" markdown="block">

**Mapa pokrytia je odhad.** Rozhodne odoslanie skúšobných správ zo samotnej stanice tam, kde bude sonda. Ak sa doska pri pripájaní reštartuje, zopakujeme pokus so spoľahlivým 5 V zdrojom a USB káblom, ktorý zvládne napájanie dosky.

</blockquote>

</details>

<details markdown="block">
<summary><strong>Ďalšie možnosti</strong> · Telekom M2M, NB‑IoT a skúška cez Wi‑Fi</summary>

**Telekom M2M Universal** je ponuka pre zariadenia z tímového podkladu. Podporuje 4G/LTE, preto ju môžeme zvážiť pre dosku Waveshare s modemom A7670E. Telekom ju ponúka firmám. Pred objednaním si overíme, či ju vie aktivovať škola, akú SIM dostaneme a či sa s nastavením od operátora dostaneme na náš server. [Tímový podklad](../Projekt%20%281%29%20%281%29.docx) · [Ponuka Telekom M2M](https://www.telekom.sk/biznis/stredne-velke-firmy/iot-konektivita)

| Balík Telekom M2M Universal | Dáta za mesiac | Mesačne s DPH |
|---|---:|---:|
| M2M Data 100 MB | 100 MB | 3,06 € |
| M2M Data 200 MB | 200 MB | 3,58 € |
| M2M Data 500 MB | 500 MB | 4,10 € |

Cenník uvádza aktivačný poplatok **1,23 €** a po vyčerpaní balíka **0,5125 € za ďalší MB**. Do spotreby sa počítajú prijaté aj odoslané dáta. Pred výberom balíka zmeriame spotrebu pri plánovanom intervale merania vrátane pripájania a opakovaných pokusov. [Cenník M2M Universal](https://www.telekom.sk/dcpublic/Cennik%20M2M%20Universal.pdf#page=1)

**NB‑IoT** sa oplatí preskúmať, ak budeme potrebovať batériovú stanicu s malým objemom dát. Tím navrhol Telekom IoT Low Power S, ktorý stojí **1,59 € mesačne s DPH** za **250 kB**. Nacenený A7670E podporuje LTE Cat‑1, takže pri NB‑IoT potrebujeme inú dosku alebo modem s podporou NB‑IoT. Pred výberom si overíme aktiváciu pre školu, pokrytie na pozemku, možnosť prístupu na náš server a celú cenu vrátane hardvéru. Otestujeme spotrebu dát vrátane prihlasovania a opakovaných pokusov. [Tímový podklad](../Projekt%20%281%29%20%281%29.docx) · [Telekom IoT Low Power](https://www.telekom.sk/biznis/stredne-velke-firmy/iot-konektivita)

**Wi‑Fi** môžeme použiť v učebni, kým riešime prenos v teréne. Daniil si tak vyskúša príjem, databázu a graf a Artur overí hodnoty zo sondy. Na pozemku by Wi‑Fi dávala zmysel, ak by tam bolo overené pokrytie. Bakalárska práca ukazuje podobnú cestu zo sondy do grafu cez Wi‑Fi. [Referenčná bakalárska práca](../final-thesis.pdf)

</details>

## Súčiastky a ceny

Orientačné ceny s DPH z **2. 12. 2026**. Na stole stačí jedna sonda, vodiče, zvolená doska alebo dvojica dosiek, antény, dátové USB káble a vlastné napájanie. Pre 4G potrebujeme aj SIM. Kúpa krabičky a powerbanky má zmysel pri terénnej skúške, ak ich škola nemá.

| Zostava na stôl | Čo kupujeme | Súčiastky | S uvedenou dopravou |
|---|---|---:|---:|
| **LoRa, jedna sonda** | 2 dosky s anténami, sonda a sada vodičov z Techfunu | 65,20 € | **65,20 €** |
| **4G, jedna sonda · 4ka** | Doska a vodiče z Elecomu, sonda z Techfunu, SIM z 4ky | 54,45 € | **61,70 €** |
| **4G, jedna sonda · Telekom** | Rovnaká doska, vodiče a sonda, SIM Easy kúpená v predajni | 55,45 € | **62,70 €** |

**4ka.** Cena SIM zahŕňa štartovací kredit 4 € a skúšobný 1 GB na 30 dní. Po skúške si overíme cenu pre konkrétny program. Pri GIGA s obnovou 4ka uvádza **2,50 € za 1 GB na 30 dní** a v prehľade balíkov pre SLOBODA uvádza aj **2 € so SMART platbou**. Do odhadu prevádzky rátame 2,50 € podľa podmienok balíka. [4ka SIM](https://www.4ka.sk/pausaly/mobilne-sluzby/4ka-sim-karta/) · [GIGA s obnovou](https://www.4ka.sk/giga-s-obnovou/) · [Dátové balíky 4ka](https://www.4ka.sk/datove-baliky/)

**Telekom Easy.** Fyzická SIM s novým číslom stojí **5 €** a zahŕňa úvodný kredit **5 €** s platnosťou 30 dní. Balík **1 GB na 30 dní stojí 3 €** a pri dostatku kreditu sa automaticky obnovuje. Pred skúškou overíme jeho aktiváciu v Telekom aplikácii. Easy je tu alternatíva pre 4G modem A7670E. Telekom IoT Low Power z tímového návrhu je služba pre NB‑IoT. [Telekom Easy](https://www.telekom.sk/volania/easy) · [Cenník balíka](https://www.telekom.sk/dcpublic/Elektronicke%20brozury%20spolocny%20cennik%20cast%20A%20-%20platny%20od%2027.10.2026.pdf#page=30)

Pri oboch SIM kartách sledujeme platnosť kreditu a balíka. Prípadný hosting naceníme podľa riešenia webovej skupiny.

<details markdown="block">
<summary><strong>Položky a ponuky</strong> · dosky, sonda, vodiče, kryt, napájanie a SIM</summary>

Ceny sú za kus alebo sadu. Stĺpec **Najlacnejšie** porovnáva uvedené ponuky bez dopravy. Počty sú pre skúšku s jednou sondou.

| Súčiastka | LoRa / 4G | Najlacnejšie | Techfun | Elecom | Drôtik-elektro | Alza | 4ka |
|---|---:|---|---|---|---|---|---|
| LilyGO LoRa32 T3 V1.6.1 (SX1276, 868 MHz) s anténou | 2 / — | **30,75 €** Techfun | [30,75 €](https://techfun.sk/produkt/lilygo-ttgo-lora32-t3-v1-6-1-esp32-lora-sx1276-868-915-mhz-s-oled-displejom/) | — | — | — | — |
| Waveshare ESP32-S3 A7670E 4G s anténou | — / 1 | **47,70 €** Elecom | — | [47,70 €](https://www.elecom.sk/esp32-s3-a7670e-4g-development-board-lte-cat-1-2g-wifi-bluetooth-telephone-call-sms-gnss-2/) | — | — | — |
| Kapacitná sonda na skúšku | 1 / 1 | **1,50 €** Techfun | [1,50 €](https://techfun.sk/produkt/kapacitny-senzor-vlhkosti-pody/) | — | — | — | — |
| Sada vodičov Dupont F–F, 20 cm | 1 / 1 | **1,25 €** Elecom | [2,20 €](https://techfun.sk/produkt/kabliky-40-kusov-20-cm/) | [1,25 €](https://www.elecom.sk/female-to-female-dupont-line-40-pin-20cm-24awg/) | [1,35 € (na vyžiadanie)](https://www.drotik-elektro.sk/arduino-platforma/835-dupont-kabel-f-f-40x-20-cm.html) | — | — |
| Vonkajšia krabička s priechodkou | 1 / 1 | **3,61 €** Drôtik-elektro | [7,40 € krabička](https://techfun.sk/produkt/emos-rozvodna-krabica-sez-acidur-6455-11p-ip67-4x-pg16-so-svorkami/) + [0,18–0,95 € priechodka](https://techfun.sk/produkt/prechodky-pre-kable-cierne-rozne-velkosti-ip68/) | — | [3,35 € krabička](https://www.drotik-elektro.sk/arduino-platforma/1442-plastova-priemyselna-krabicka-ip65.html) + [0,26 € PG7](https://www.drotik-elektro.sk/arduino-platforma/121741-pg7-kablova-vodotesna-prichytka-3-6-5-mm-seda.html) | — | — |
| USB powerbanka, 10 000 mAh | 1 / 1 | **15,99 €** Alza | [cca 19 €](https://techfun.sk/produkt/emos-powerbanka-betaq-10-000-20-000-mah-225-w-cierna/) | — | — | [15,99 €](https://m.alza.sk/alzapower-onyx-gen2-10000-mah-power-delivery-22-5-w-cierna-d12907561.htm) | — |
| Štartovacia SIM karta | — / 1 | **4 €** 4ka | — | — | — | — | [4 €](https://www.4ka.sk/pausaly/mobilne-sluzby/4ka-sim-karta/) |

Alternatívou k SIM v tabuľke je fyzická [Telekom Easy za 5 €](https://www.telekom.sk/volania/easy). Do zostavy kupujeme jednu kartu podľa pokrytia na pozemku.

- **Pripojenie sondy.** S Arturom overíme napájacie napätie sondy, výstupný rozsah a voľný analógový vstup (ADC) konkrétnej dosky. Vyberieme vodiče podľa konektorov. Pri LilyGO predajca uvádza nespájkované lišty v balení, preto môže byť potrebná spájkovačka. [Meranie pôdy](../meranie-pody/README.md) · [LILYGO](https://wiki.lilygo.cc/products/t3-series/t3-lora32/)
- **Napájanie.** Na stole použijeme USB napájanie. V teréne overíme, či powerbanka vydrží pripájanie modemu aj prestávku medzi meraniami. Niektoré powerbanky sa pri malom odbere vypnú. Výdrž odmeriame na celej stanici.
- **Kryt.** Pred objednávkou overíme vnútorné rozmery, miesto na konektory a polomer ohybu kábla. Priechodku vyberieme podľa vonkajšieho priemeru kábla a montážneho otvoru. PG7 z tabuľky tesní kábel s priemerom 3–6,5 mm a metrická priechodka z Techfunu potrebuje zodpovedajúci otvor. Lacná sonda je na skúšku, jej elektroniku treba chrániť pred vodou. Pre dlhodobé nasadenie koncept TerraGuard navrhuje krytie aspoň IP66, utesnené priechodky a solárne napájanie s batériou. [Koncept TerraGuard](../terraguard-projektova-dokumentacia.docx) · [Návrh zemnej sondy a kalibrácie](../zemny-senzor-parametrov-pody.pdf)

</details>

<details markdown="block">
<summary><strong>Cena nákupu do terénu</strong> · doprava a druhá sonda</summary>

Pri objednávke rátame s platbou vopred a výdajným miestom, kde je dostupné. K cene treba pripočítať prípadný ďalší kábel, úchyty alebo úpravu krytu. Cena a dostupnosť sa môžu do nákupu zmeniť.

| Variant s jednou sondou | Kde objednať | Spolu s dopravou |
|---|---|---:|
| LoRa, jedna objednávka | Všetko z Techfunu | cca 91,78–92,55 € |
| LoRa, dva obchody | Súčiastky z Techfunu, powerbanka z Alzy do AlzaBoxu | cca 90,62–91,39 € |
| LoRa, lacnejší kryt | Dosky, sonda a vodiče z Techfunu, kryt a priechodka z Drôtik-elektro, powerbanka z Alzy | 86,65 € + doprava Drôtik-elektro |
| 4G, zoskupený nákup | Doska a vodiče z Elecomu, sonda, kryt, priechodka a powerbanka z Techfunu, SIM z 4ky | cca 88,28–89,05 € |
| 4G, lacnejší kryt | Doska a vodiče z Elecomu, sonda z Techfunu, kryt a priechodka z Drôtik-elektro, powerbanka z Alzy, SIM z 4ky | 83,15 € + doprava Drôtik-elektro |

Pri kúpe Telekom Easy v predajni pripočítame k obom 4G variantom v tabuľke **1 €**. Zoskupený nákup tak vychádza na **89,28–90,05 €** a nákup s lacnejším krytom na **84,15 € + doprava Drôtik-elektro**. Ak si SIM objednáme kuriérom, cenu doručenia overíme pri objednávke.

Pri lacnejšom kryte sa úspora oproti zoskupenému nákupu oplatí overiť podľa dopravy v košíku. Ak máme vlastnú powerbanku, odpadne jej cena a pri samostatnej objednávke aj doprava z Alzy.

| Obchod | Výdajné miesto alebo box | Kuriér na adresu |
|---|---|---|
| [Techfun](https://techfun.sk/sposob-platby-a-dorucenia/) | GLS ParcelShop 2,75 €, Packeta 2,99 €. Obe možnosti zdarma nad 50 €. | GLS 3,95 €, zdarma nad 80 € |
| [Elecom](https://www.elecom.sk/doprava-a-platba/) | Packeta 4,50 €, zdarma nad 50 € | DPD 4,50 €, zdarma nad 50 € |
| [Drôtik-elektro](https://www.drotik-elektro.sk/doprava-tovaru.htm) | Packeta alebo GLS ParcelShop/ParcelBox. Cenu treba overiť v košíku. | Cena v košíku |
| [Alza](https://www.alza.sk/dorucenie) | AlzaBox od 1,85 € pri platbe vopred | Štandardne 3,58 € |
| [4ka](https://www.4ka.sk/vyhody-eshopu/) | — | Doručenie SIM zdarma |

**Druhá sonda pri prijímači** pridá k uvedeným cenám minimálne **1,50 €** za sondu. **Druhý samostatný vysielač** pridá **32,25 €** za dosku a sondu. Pre druhý vonkajší uzol ešte treba vodiče, vlastné napájanie a kryt. Pri nákupe všetkého z Techfunu je rozšírený odhad **124,03–124,80 €** bez druhého krytu a napájania, pri použití vodičov z existujúcej sady.

</details>

## Čo overíme pred rozhodnutím

<details markdown="block">
<summary><strong>Skúška na stole a na pozemku</strong> · postup, výsledok a ďalší krok</summary>

1. **Skúšobná správa.** Dohodneme ID stanice, jedinečné ID merania, čas, hodnotu a jednotku. Na rádiový test stačí známa hodnota s poradovým číslom. Pri LoRa ju najprv skontrolujeme v sériovom monitore a pri 4G v zázname na serveri.
2. **LoRa na trase.** Prijímač necháme v plánovanom mieste a pošleme po 20 správ z krátkej vzdialenosti a z plánovanej polohy sondy. Ak trasa umožňuje, pridáme body okolo 50 a 100 m. Zapíšeme výšku antén, prekážky a počet jedinečných správ. Odstup medzi správami nastavíme podľa ich dĺžky a podmienok pre zvolený kanál.
3. **4G na mieste sondy.** S vybraným modemom a SIM pošleme 20 správ. Zapíšeme operátora, či sa modem prihlásil do LTE a koľko jedinečných správ sa uložilo na serveri. Ak máme obe SIM, porovnáme 4ku a Telekom na rovnakom mieste s tou istou doskou a anténou.
4. **Vyhodnotenie.** Ako prvú hranicu navrhujeme **aspoň 19 z 20 správ** z plánovaného miesta. Pri slabšom výsledku zmeníme jednu vec, napríklad polohu antény alebo operátora, a pokus zopakujeme. Pre pravidelný zber vyskúšame prenos aj v ďalšom čase. Pri dvoch vysielačoch vyhodnotíme počet správ z každej stanice zvlášť.
5. **Meranie v grafe.** Pripojíme sondu a porovnáme suchú a navlhčenú pôdu. V databáze nájdeme záznam podľa ID a v grafe skontrolujeme bod s rovnakým časom a hodnotou. Pokiaľ sonda nemá kalibráciu, použijeme označenie surovej hodnoty alebo mV podľa zapojenia. Chýbajúcu správu zaznamenáme ako výpadok. Ak posielame meranie znova, v databáze má zostať len jeden záznam s daným ID.

| Variant a miesto | Vzdialenosť alebo operátor | Podmienky | Odoslané | Jedinečné prijaté | Výsledok |
|---|---|---|---:|---:|---|
| | | | | | |

</details>

<blockquote class="terranet-note" markdown="block">

**Na najbližšie stretnutie** potrebujeme dohodnúť miesto sondy a prijímača, počet meracích miest a to, či graf stačí lokálne. Artur potvrdí sondu a zapojenie, Daniil spôsob príjmu a formát záznamu. Ja podľa toho spresním zostavu a skúšku na pozemku. [Meranie pôdy](../meranie-pody/README.md) · [Spracovanie údajov](../spracovanie-udajov/README.md)

</blockquote>
