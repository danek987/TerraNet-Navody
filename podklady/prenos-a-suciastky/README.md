---
permalink: /podklady/prenos-a-suciastky/
---

# Prenos údajov a súčiastky

[Späť na podklady](../README.md) · [Úvod TerraNetu](../../README.md)

Sonda meria vlhkosť pôdy a ESP32 číta jej hodnotu. V [návrhu zo stretnutia 15. 12.](#skola) posiela údaje vysielač cez LoRa do prijímača, ktorý má prístup k Wi-Fi. Nižšie sú aj možnosti zapojenia cez USB a mobilnú sieť.

<nav class="terranet-nav" aria-label="Časti podkladu">
  <ul>
    <li><a href="#schema">Schéma ESP32 + LoRa</a></li>
    <li><a href="#moznosti">Možnosti prenosu</a></li>
    <li><a href="#ceny">Súčiastky a ceny</a></li>
    <li><a href="#skola">Stav po stretnutí</a></li>
  </ul>
</nav>

<h2 id="schema">Schéma ESP32 + LoRa</h2>

Návrh zo stretnutia 15. 12. 2026 pre jednu sondu na pozemku. Konkrétne modely súčiastok a spôsob príjmu meraní na webe sa ešte majú overiť.

<figure class="terranet-flow" aria-label="Cesta údaja zo sondy cez LoRa a Wi-Fi do Google Workspace">
  <div class="terranet-flow-track">
    <div class="terranet-flow-node">
      <span>Na pozemku</span>
      <strong>Sonda a vysielač</strong>
      <span>ESP32 prečíta sondu. LoRa rádio s anténou odošle údaj.</span>
    </div>
    <div class="terranet-flow-link">LoRa 868 MHz</div>
    <div class="terranet-flow-node">
      <span>Pri škole</span>
      <strong>Prijímač</strong>
      <span>Druhé LoRa rádio zachytí správu. ESP32 ju môže poslať cez Wi-Fi na internet.</span>
    </div>
    <div class="terranet-flow-link">Wi-Fi a internet</div>
    <div class="terranet-flow-node">
      <span>Na internete</span>
      <strong>Google Workspace</strong>
      <span>Meranie sa môže uložiť do Google Tabuliek a zobraziť v TerraGuarde.</span>
    </div>
  </div>
  <figcaption class="terranet-flow-next"><strong>Neskôr na webe</strong> · Z uloženého času a hodnoty vznikne bod v grafe.</figcaption>
</figure>

Ukážkový web zatiaľ môže používať skúšobné hodnoty. [Google Workspace](../google-workspace/README.md) · [LoRa spojenie dvoch zariadení](../prilohy/2026-12-15/PointToPoint.png) · [Možnosti topológie siete](../prilohy/2026-12-15/TopologiaSiete2.png)

<blockquote class="terranet-note" markdown="block">

**Prvá skúška na praxi počíta s ESP32, snímačom a displejom.** Hodnota sa zobrazí priamo na displeji. Notebook cez USB sa hodí na nahratie programu a kontrolu odčítaných údajov. Percentá vlhkosti majú zmysel po kalibrácii. [Zapojenie sondy](../meranie-pody/README.md) · [Zápis zo stretnutia](../../stretnutia/README.md#stretnutie-15-12-2026)

</blockquote>

<h2 id="moznosti">Možnosti prenosu</h2>

| | LoRa | Mobilná sieť 4G |
|---|---|---|
| Kam ide správa | Do vlastného prijímača, napríklad pri škole. | Cez SIM a mobilnú sieť na server. |
| Podľa čoho vyberať | Kde môže byť prijímač a aké prekážky sú medzi anténami. | Aké je na pozemku pokrytie Telekomu. |
| Prevádzka | Rádiový spoj funguje bez SIM, internetu a poplatku za prenos. | Potrebuje dátový balík a dostupný server. |

Mapa a telefón pomôžu pri odhade pokrytia 4G. Skutočný dosah LoRa aj kvalitu prenosu 4G ukáže skúška s konkrétnou technikou na pozemku. [Mapa Telekomu](https://www.telekom.sk/mapa)

<details markdown="block">
<summary><strong>LoRa podrobnejšie</strong> · čo môže prerušiť prenos</summary>

[![Príjem správy cez LoRa a postup pri výpadku.](./schema-lora.png)](./schema-lora.png)

Obe rádiá používajú zhodnú frekvenciu a nastavenia. Pri chýbajúcej správe môže byť problém v rádiovom spoji, USB alebo formáte správy. Zvolený kanál má pravidlá pre vysielací výkon a čas vysielania. [Podmienky rádiovej prevádzky na Slovensku](https://www.teleoff.gov.sk/files/urad/odbory-oddelenia/odbor-spravy-frekvencneho-spektra/sprava-frekvencii-regulacia/vseobecne-povolenia/53552_zverejnenie_vpr-02_2022_n-srd.pdf)

</details>

<details markdown="block">
<summary><strong>4G podrobnejšie</strong> · modem, server a balíky Telekomu</summary>

[![Odoslanie správy cez 4G a postup pri výpadku.](./schema-sim.png)](./schema-sim.png)

Doska **Waveshare ESP32-S3 A7670E** má 4G modem, LTE anténu a 5 V USB napájanie. S aktívnou SIM môže poslať meranie cez HTTPS na server. Pri výpadku ho môže uložiť a poslať neskôr s rovnakým ID, aby sa na serveri nezapísalo dvakrát. [Waveshare](https://www.waveshare.com/ESP32-S3-A7670E-4G.htm)

| Telekom | Objem dát | Cena s DPH |
|---|---:|---:|
| Easy | 1 GB na 30 dní | 3 € za 30 dní |
| M2M Universal | 100 / 200 / 500 MB mesačne | 3,06 / 3,58 / 4,10 € mesačne |
| IoT Low Power S / M | 250 kB / 1 MB mesačne | 1,59 / 3,68 € mesačne |

Fyzická SIM **Easy** stojí 5 € a obsahuje úvodný kredit 5 € na 30 dní. Balík sa obnovuje pri dostatku kreditu. [Telekom Easy](https://www.telekom.sk/volania/easy) · [Cenník balíka Easy](https://www.telekom.sk/dcpublic/Elektronicke%20brozury%20spolocny%20cennik%20cast%20A%20-%20platny%20od%2027.10.2026.pdf#page=30)

**M2M Universal** je firemná ponuka. Aktivácia stojí 1,23 €. Po vyčerpaní balíka stojí ďalší MB 0,5125 €. Počítajú sa odoslané aj prijaté dáta. Dostupnosť pre školu závisí od operátora. [Cenník M2M Universal](https://www.telekom.sk/dcpublic/Cennik%20M2M%20Universal.pdf#page=1)

**IoT Low Power** používa NB‑IoT a potrebuje iný modem než uvedený A7670E. [Telekom IoT Low Power](https://www.telekom.sk/biznis/stredne-velke-firmy/iot-konektivita)

</details>

<h2 id="ceny">Súčiastky a ceny</h2>

### Zdieľané súpravy Seeed

| Súprava | Kde sa hodí |
|---|---|
| **XIAO ESP32S3 + Wio-SX1262** | Má LoRa aj Wi-Fi, takže môže fungovať ako prijímač s prístupom na internet. Dá sa použiť aj na strane vysielača. [Produktový odkaz](https://www.seeedstudio.com/Wio-SX1262-with-XIAO-ESP32S3-p-5982.html) · [Dokumentácia](https://wiki.seeedstudio.com/wio_sx1262_with_xiao_esp32s3_kit/) |
| **XIAO nRF52840 + Wio-SX1262** | Má LoRa a Bluetooth LE. Je možnosťou pre úsporný vysielač. Pri návrhu prijímača s Wi-Fi by potrebovala ďalšie zariadenie na odoslanie údajov do internetu. [Produktový odkaz](https://www.seeedstudio.com/XIAO-nRF52840-Wio-SX1262-Kit-for-Meshtastic-p-6400.html) · [Dokumentácia](https://wiki.seeedstudio.com/xiao_nrf52840%26_wio_SX1262_kit_for_meshtastic/) |

Prídavné dosky Wio-SX1262 majú v týchto dvoch súpravách odlišné konektory. Pri nákupe samostatného modulu záleží na tom, pre ktorú dosku XIAO je určený. [Porovnanie konektorov od Seeed](https://wiki.seeedstudio.com/wio_sx1262_with_xiao_esp32s3_kit/#hardware-overview)

### Cenové porovnanie zostáv

Ceny s DPH z **11. 12. 2026**, bez dopravy. V každej zostave je aj sonda za 1,50 € a vodiče za 1,25 €. Počíta sa s vlastnými USB káblami a napájaním. Tabuľka ukazuje štyri konkrétne zostavy. [Sonda](https://techfun.sk/produkt/kapacitny-senzor-vlhkosti-pody/) · [Vodiče](https://www.elecom.sk/female-to-female-dupont-line-40-pin-20cm-24awg/)

| Zostava | Čo k sonde patrí | Spolu |
|---|---|---:|
| **USB na praxi** | 1× ESP32 NodeMCU s pripájkovanými pinmi za 7,95 €. [Techfun – ESP32](https://techfun.sk/produkt/vyvojova-doska-node-mcu-esp32-wifi-bluetooth/) | **10,70 €** |
| **LoRa so súpravou Seeed** | 2× XIAO ESP32S3 + Wio‑SX1262 s anténami, každá po 17,16 €. [MESH24 – RPI‑SEE319](https://mesh24.eu/sk/katalog) | **37,07 €** |
| **LoRa k dvom školským ESP32** | 2× rádio RFM95W‑868S2R po 8,58 € a 2× anténa po 3,86 €. [TME – rádio](https://www.tme.eu/sk/details/rfm95w-868s2/moduly-rf/hope-microelectronics/rfm95w-868s2r/) · [Drôtik-elektro – anténa](https://www.drotik-elektro.sk/arduino-platforma/3171-nicerf-868mhz-antena-prutova-sw868-zt48-48-mm.html) | **27,63 € + montáž** |
| **4G so SIM** | 1× Waveshare A7670E za 47,70 € a SIM Telekom Easy za 5 €. Dátový balík sa účtuje zvlášť. [Elecom – Waveshare](https://www.elecom.sk/esp32-s3-a7670e-4g-development-board-lte-cat-1-2g-wifi-bluetooth-telephone-call-sms-gnss-2/) · [Telekom Easy](https://www.telekom.sk/volania/easy) | **55,45 €** |

### Porovnanie ponúk

Ceny za kus alebo uvedené balenie s DPH, bez dopravy. Pri lacných dieloch môže byť výhodnejšia jedna spoločná objednávka. Dostupnosť platí k 11. 12. 2026.

Príklad na skúšku cez USB vychádza na **6,50 € bez dopravy**. Tvorí ho doska DevKitC a vodiče z Elecomu a kapacitná sonda z Drôtik-elektro. Rozpočet počíta s dátovým USB káblom zo školy.

| Súčiastka | Ponuka | Ďalšia možnosť | Použitie |
|---|---|---|---|
| **Doska ESP32** | [Elecom – DevKitC, 3,90 €](https://www.elecom.sk/zakladna-vyvojova-doska-esp32-devkitc/) | [Drôtik-elektro – DevKit V1, 7,59 €](https://www.drotik-elektro.sk/arduino-platforma/1581-vyvojova-doska-esp32-devkitv1-30pin-usb-micro.html) · [Techfun – NodeMCU s pinmi, 7,95 €](https://techfun.sk/produkt/vyvojova-doska-node-mcu-esp32-wifi-bluetooth/) | Číta sondu. Piny sa môžu líšiť podľa dosky. |
| **Doska a LoRa rádio s anténou** | [MESH24 – XIAO ESP32S3 + Wio‑SX1262, 17,16 €](https://mesh24.eu/sk/katalog) | [RLX – rovnaká súprava, 15,98 € (vypredaná)](https://rlx.sk/sk/meshtastic-meshcore/10964-xiao-esp32s3-wio-sx1262-kit-for-meshtastic-lora-se-102010611.html) | Jedna súprava na vysielač a druhá na prijímač. |
| **LoRa rádio RFM95W pre 868 MHz** | [TME – 8,58 €](https://www.tme.eu/sk/details/rfm95w-868s2/moduly-rf/hope-microelectronics/rfm95w-868s2r/) | [Techfun – 9,90 € (variant 868 MHz vypredaný)](https://techfun.sk/produkt/komunikacny-modul-sx1276-lora-433-868-915-mhz/) | K existujúcej ESP32. Potrebuje montáž a anténu. |
| **LoRa anténa pre 868 MHz** | [Drôtik-elektro – NiceRF SW868‑ZT48, 3,86 €](https://www.drotik-elektro.sk/arduino-platforma/3171-nicerf-868mhz-antena-prutova-sw868-zt48-48-mm.html) | — | Pre samostatné rádio s vhodným SMA pripojením. |
| **Doska s 4G modemom A7670E** | [Elecom – 47,70 €](https://www.elecom.sk/esp32-s3-a7670e-4g-development-board-lte-cat-1-2g-wifi-bluetooth-telephone-call-sms-gnss-2/) | — | K doske patrí aj [Telekom Easy – SIM za 5 €](https://www.telekom.sk/volania/easy). |
| **Vlhkosť pôdy · kapacitná sonda v1.2** | [Drôtik-elektro – 1,35 €](https://www.drotik-elektro.sk/arduino-platforma/4875-podny-analogovy-vlhkomer-s-antikoroznou-sondou-v1.2.html) | [Techfun – 1,50 €](https://techfun.sk/produkt/kapacitny-senzor-vlhkosti-pody/) | Analógový údaj do ESP32. Percentá až po kalibrácii. |
| **Teplota pôdy · DS18B20 s káblom 1 m** | [Drôtik-elektro – 2,04 €](https://www.drotik-elektro.sk/arduino-platforma/848-vodeodolny-teplomer-pre-jednodoskove-pocitace-ds18b20-1-meter.html) | [Elecom – 1,60 € (zvyčajne 3–7 pracovných dní)](https://www.elecom.sk/ds18b20-s-kablom-v-puzdre/) · [Techfun – 3,75 € (1 m vypredaný)](https://techfun.sk/produkt/original-ds18b20-kabel-1-meter/) | Na dátový vodič patrí rezistor 4,7 kΩ. |
| **Teplota a vlhkosť vzduchu · DHT22** | [Drôtik-elektro – modul s vodičmi, 6,48 €](https://www.drotik-elektro.sk/arduino-platforma/122956-dht22-senzor-merania-teploty-a-relativnej-vlhkosti.html) | [Techfun – verzia na doske s káblikmi, 6,50 €](https://techfun.sk/produkt/senzor-teploty-a-vlhkosti-dht22/) | Voliteľný vzduchový snímač. |
| **Teplota a vlhkosť vzduchu · AHT10** | [Elecom – 1,60 €](https://www.elecom.sk/aht10-high-precision-digital-temperature-and-humidity-sensor-measurement-module-i2c-communication/) | — | Lacnejšia alternatíva k DHT22. Používa I²C a vlastnú knižnicu. |
| **Rezistor 4,7 kΩ** | [Drôtik-elektro – 0,04 €](https://www.drotik-elektro.sk/arduino-platforma/7660-metalizovany-rezistor-4k7-0-25w-1.html) | — | K snímaču DS18B20. |
| **Prepojovacie vodiče F–F, 40 ks** | [Elecom – 1,25 €](https://www.elecom.sk/female-to-female-dupont-line-40-pin-20cm-24awg/) | [Drôtik-elektro – 1,35 € (na vyžiadanie)](https://www.drotik-elektro.sk/arduino-platforma/835-dupont-kabel-f-f-40x-20-cm.html) | Typ koncoviek závisí od dosky a snímača. |
| **Nepájivé pole** | [Elecom – 830 bodov, 2,05 €](https://www.elecom.sk/skusobna-nepajiva-doska-830bodov/) | [Techfun – 400 bodov, 1,20 € (vypredané)](https://techfun.sk/produkt/nepajive-pole-400-bodov/) | Na zapojenie a skúšanie na stole. |
| **Krabička do terénu** | [Drôtik-elektro – IP65, 3,35 €](https://www.drotik-elektro.sk/arduino-platforma/1442-plastova-priemyselna-krabicka-ip65.html) + [PG7, 0,26 €](https://www.drotik-elektro.sk/arduino-platforma/121741-pg7-kablova-vodotesna-prichytka-3-6-5-mm-seda.html) | [Techfun – EMOS IP67, 7,40 €](https://techfun.sk/produkt/emos-rozvodna-krabica-sez-acidur-6455-11p-ip67-4x-pg16-so-svorkami/) | Rozmer krabičky a priechodky závisí od dosky a kábla. |
| **USB powerbanka, 10 000 mAh** | [Techfun – EMOS BetaQ, 15,25 €](https://techfun.sk/produkt/emos-powerbanka-betaq-10-000-20-000-mah-225-w-cierna/) | [Alza – Onyx Gen2, 15,99 €](https://m.alza.sk/alzapower-onyx-gen2-10000-mah-power-delivery-22-5-w-cierna-d12907561.htm) | Na skúšku mimo dosahu USB napájania. |

<details markdown="block">
<summary><strong>Detaily k zostavám</strong> · montáž a ďalšie snímače</summary>

- **Seeed.** ESP32 a rádio sa v súprave spoja konektorom. Pribalená anténa je na skúšku. Pri programe a pripájaní sondy platí zapojenie pinov pre XIAO. [Seeed – súprava a zapojenie](https://wiki.seeedstudio.com/xiao_esp32s3_%26_wio_SX1262_kit_for_meshtastic/) · [RadioLib – príklad priameho prenosu SX1262](https://github.com/jgromes/RadioLib/blob/master/examples/SX126x/SX126x_PingPong/SX126x_PingPong.ino)
- **RFM95W.** Samostatné rádio sa spájkuje. S ESP32 sa prepája cez SPI pri 3,3 V. Uvedená anténa potrebuje pripojenie cez SMA samicu. Pri kúpe oboch ESP32 cena stúpne na **43,53 € + montáž**. [HopeRF – dátový list](https://www.hoperf.com/uploads/RFM95W-V2.0_1695351437.pdf) · [NiceRF – anténa](https://www.nicerf.com/rf-antenna/868mhz-rod-antenna-sw868-zt48.html)
- **Dve vzdialené sondy.** Potrebujú dva vysielače a jeden spoločný prijímač. Tri súpravy Seeed, dve sondy a jedna sada vodičov vychádzajú na **55,73 €** bez dopravy.
- **Ďalšie snímače.** Teplotu pôdy vie merať káblový **DS18B20 za 2,04 €** s rezistorom 4,7 kΩ. Teplotu a vlhkosť vzduchu vie merať **DHT22 na doske za 6,50 €**. [DS18B20](https://www.drotik-elektro.sk/arduino-platforma/848-vodeodolny-teplomer-pre-jednodoskove-pocitace-ds18b20-1-meter.html) · [DHT22](https://techfun.sk/produkt/senzor-teploty-a-vlhkosti-dht22/)
- **Iné dosky LoRa.** Dve LilyGO LoRa32 so sondou a vodičmi vychádzali na **64,25 €**. Techfun mal dosky 11. 12. vypredané. Ďalšou možnosťou je Heltec WiFi LoRa 32 V3 vo verzii 863–870 MHz. [Techfun – LilyGO](https://techfun.sk/produkt/lilygo-ttgo-lora32-t3-v1-6-1-esp32-lora-sx1276-868-915-mhz-s-oled-displejom/) · [Heltec – doska](https://heltec.org/project/wifi-lora-32-v3)

</details>

<h2 id="skola">Stav po stretnutí 15. 12. 2026</h2>

Podľa zápisu mala škola **2 dosky ESP**. V poznámkach sú uvedené ďalšie **2 dosky ESP a snímače na prax**. Konkrétny model dosky ani displeja v zápise uvedený nie je. [Zápis zo stretnutia](../../stretnutia/README.md#stretnutie-15-12-2026)

| Časť zostavy | Súčiastky |
|---|---|
| **Prvé zapojenie na praxi** | Doska ESP32, snímač a displej. Pre vlhkosť pôdy je príkladom kapacitná sonda, pre teplotu pôdy DS18B20. K stolovej skúške patria vodiče, prípadne nepájivé pole a dátový USB kábel. [Snímače a zapojenie](../meranie-pody/README.md) · [Príklad displeja I²C OLED](https://techfun.sk/produkt/oled-0-91-display-128x32/) |
| **Vysielač na pozemku** | ESP, snímače, LoRa modul a anténa. Návrh napájania uvádza solárny panel, batériu a napäťový menič. V zápise je aj dióda na doplnenie do schémy. |
| **Prijímač pri škole** | ESP s Wi-Fi, LoRa modul a anténa. Prijímač zachytí merania z pozemku a má ich cez Wi-Fi odoslať ďalej. |

V pracovnom výkrese sú navyše označené chránená Li‑Pol batéria, nabíjanie, časovač a rezistor 10 kΩ. Ide o položky z návrhu schémy. Konkrétne typy a parametre napájania zostali otvorené. [Pracovný výkres v draw.io](../prilohy/2026-12-15/Untitled%20Diagram.drawio)

Kryt a samostatné napájanie sú potrebné podľa miesta použitia. Doprava závisí od predajcu a veľkosti objednávky. Na dlhšie vonkajšie nasadenie koncept TerraGuard ráta s krytím aspoň IP66 a utesnenými priechodkami. [Koncept TerraGuard](../terraguard-projektova-dokumentacia.docx)


[Doprava Techfun](https://techfun.sk/sposob-platby-a-dorucenia/) · [Doprava Elecom](https://www.elecom.sk/doprava-a-platba/) · [Doprava Drôtik-elektro](https://www.drotik-elektro.sk/doprava-tovaru.htm) · [Doprava Alza](https://www.alza.sk/dorucenie)
