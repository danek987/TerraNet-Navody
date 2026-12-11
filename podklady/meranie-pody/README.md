---
permalink: /podklady/meranie-pody/
---

# Meranie parametrov pôdy

[Späť na podklady](../README.md) · [Úvod TerraNetu](../../README.md)

Na začiatok stačia dva základné parametre pôdy: **vlhkosť** a **teplota**. Obidva sa dajú merať lacnými snímačmi, ktoré sa pripoja priamo k doskám zo stránky [Prenos údajov a súčiastky](../prenos-a-suciastky/README.md). Ceny sú s DPH podľa ponuky Techfunu z **8. 12. 2026**.

<nav class="terranet-nav" aria-label="Časti podkladu">
  <ul>
    <li><a href="#senzory">Snímače</a></li>
    <li><a href="#piny-dosky">Zapojenie</a></li>
    <li><a href="#kontrola-merania">Skúška merania</a></li>
    <li><a href="#dalsie-merania">Ďalšie parametre</a></li>
  </ul>
</nav>

| Parameter | Prečo ho merať | Snímač | Cena |
|---|---|---|---:|
| Vlhkosť pôdy | Ukáže, či je pôda suchá a rastliny potrebujú vodu. | [Kapacitná sonda v1.2](https://techfun.sk/produkt/kapacitny-senzor-vlhkosti-pody/) | 1,50 € |
| Teplota pôdy | Ukáže mráz a prehriatie. Pomôže vysvetliť zmeny vo vlhkosti. | [DS18B20 vo vodotesnom puzdre, kábel 1 m](https://techfun.sk/produkt/original-ds18b20-kabel-1-meter/) | 3,75 € |

<a id="senzory"></a>

## Ako snímače fungujú

<details markdown="block">
<summary><strong>Vlhkosť pôdy</strong> · kapacitná sonda</summary>

Sonda tvorí s pôdou kondenzátor. Voda v pôde mení jeho kapacitu, a tým aj napätie na výstupe sondy. **Čím je pôda vlhšia, tým nižšiu hodnotu doska prečíta.** Percentá vlhkosti dostaneme až kalibráciou.

1. **Rýchla kalibrácia.** Sonda vo vzduchu zodpovedá približne 0 %, sonda vo vode po vyznačenú čiaru približne 100 %.
2. **Presnejšia kalibrácia.** Vezmi vzorku pôdy z pozemku a nechaj ju vyschnúť. Potom pridávaj odmerané množstvo vody až po nasýtenie a pri každom kroku si zapíš nameranú hodnotu. Rôzne pôdy dávajú rôzne výsledky.

Oba postupy opisuje [bakalárska práca VUT v Brne (2021)](../final-thesis.pdf) v kapitole 1.1.5. V jej firmvéri sú hodnoty 3320 pre vzduch a 1290 pre vodu.

- Sondu zasúvaj do pôdy iba po vyznačenú čiaru. Elektronika navrchu nie je chránená, zalej ju lakom alebo ju prekry zmršťovacou bužírkou.
- Ak sonda pri 3,3 V nereaguje, pozri čip časovača na sonde. [TLC555](https://www.ti.com/lit/ds/symlink/tlc555.pdf) pracuje od 2 V, [NE555](https://www.ti.com/lit/ds/symlink/ne555.pdf) potrebuje aspoň 4,5 V.

</details>

<details markdown="block">
<summary><strong>Teplota pôdy</strong> · DS18B20</summary>

Digitálny snímač v kovovom puzdre na kábli. Zakop ho vedľa sondy vlhkosti do hĺbky koreňov. Meria od −55 do 125 °C. V rozsahu −10 až 85 °C má presnosť ±0,5 °C, preto ho netreba kalibrovať. [Dátový list DS18B20](https://www.analog.com/media/en/technical-documentation/data-sheets/DS18B20.pdf)

Na jeden dátový vodič sa dá pripojiť viac snímačov DS18B20. Každý má vlastné ID, takže sa dá merať napríklad v dvoch hĺbkach.

</details>

<a id="piny-dosky"></a>

## Zapojenie

[![Zapojenie kapacitnej sondy a snímača DS18B20 k doske ESP32. Rezistor 4,7 kΩ je medzi dátovým vodičom a 3V3.](./schema-zapojenia.png)](./schema-zapojenia.png)

| | Kapacitná sonda | DS18B20 |
|---|---|---|
| Napájanie | VCC → 3V3, GND → GND | VCC → 3V3, GND → GND |
| Signál | AOUT → analógový vstup **ADC1** | DATA → ľubovoľný digitálny pin, rezistor 4,7 kΩ medzi DATA a 3V3 |
| LilyGO T3 V1.6.1 | napríklad GPIO 36 | napríklad GPIO 4 |

<details markdown="block">
<summary><strong>Na čo dať pozor</strong> · piny, napájanie a kryt</summary>

- **Piny.** Na ESP32 čítaj analógové hodnoty iba na ADC1. ADC2 používa aj Wi-Fi a pri zapnutej Wi-Fi z neho údaje neprečítaš. Na LilyGO T3 V1.6.1 už GPIO 32, 33 a 35 používa LoRa a meranie batérie. Voľné vstupy ADC1 sú GPIO 34, 36 a 39. Pri doskách Heltec a Waveshare over voľné piny v schéme dosky. [Espressif – ADC a Wi-Fi](https://docs.espressif.com/projects/esp-idf/en/v4.4/esp32/api-reference/peripherals/adc.html) · [LILYGO – piny dosky](https://wiki.lilygo.cc/products/t3-series/t3-lora32/)
- **Napájanie.** Obidva snímače berú len niekoľko mA. Powerbanka zo základnej zostavy ich utiahne spolu s doskou.
- **Kryt.** Do krabičky vedú dva káble, preto treba dve priechodky. Pri lacnejšom kryte z Drôtik-elektro to znamená ešte jednu [priechodku PG7](https://www.drotik-elektro.sk/arduino-platforma/121741-pg7-kablova-vodotesna-prichytka-3-6-5-mm-seda.html) za 0,26 €.
- **Dĺžka vodičov.** Ak predlžuješ vodiče sondy vlhkosti, drž ich čo najkratšie. Analógový signál na dlhom vedení zachytáva rušenie.

</details>

## Odčítanie údajov na ESP32

Sonda vlhkosti dáva napätie, ktoré ESP32 prečíta funkciou `analogRead()`. Pre DS18B20 sa používajú knižnice **OneWire** a **DallasTemperature**. Nainštaluješ ich v Arduino IDE cez **Library Manager** a ukážkové programy nájdeš v **File → Examples**. [DallasTemperature na GitHube](https://github.com/milesburton/Arduino-Temperature-Control-Library)

Ukladaj aj nameranú surovú hodnotu, nielen percentá. Pri novej kalibrácii sa tak staré merania dajú prepočítať. Čo má obsahovať jedno meranie: [Spracovanie údajov](../spracovanie-udajov/README.md).

<a id="kontrola-merania"></a>

## Ako meranie overiť

| Snímač | Skúška | Očakávaný výsledok |
|---|---|---|
| Kapacitná sonda | Zmeraj suchú pôdu v kvetináči, potom ju zalej. | Po zaliatí hodnota výrazne klesne. |
| DS18B20 | Ponor snímač do pohára vody s ľadom. | Približne 0 °C. |

<blockquote class="terranet-note" markdown="block">

**Najprv na stole, potom vonku.** Snímače najprv vyskúšaj s doskou cez USB a kvetináčom. Až keď merania dávajú zmysel, daj ich do krytu a na pozemok.

</blockquote>

<a id="dalsie-merania"></a>

## Ďalšie parametre pôdy

<details markdown="block">
<summary><strong>pH, vodivosť a živiny</strong> · prečo ich zatiaľ nemeriame</summary>

| Parameter | Ako sa meria | Prečo nie teraz |
|---|---|---|
| pH | Sklená pH elektróda, ktorá sa kalibruje v pufrových roztokoch pH 4 a 7. | Elektródy sú určené do vody. Aj [priemyselná súprava DFRobot](https://techfun.sk/produkt/dfrobot-gravity-priemyselny-analogovy-ph-senzor-v2-suprava-24-7/) za 77,50 € vydrží asi pol roka ponorenia. pH pôdy sa mení pomaly, stačí ho zmerať ručne zo vzorky pôdy rozmiešanej v destilovanej vode. |
| Vodivosť (EC) | Elektródy v pôde merajú, ako dobre pôda vedie prúd. Vodivosť rastie s množstvom rozpustených solí. | Výsledok silno závisí od vlhkosti a teploty pôdy. Zmysel má až vtedy, keď tieto dve veličiny meriame spoľahlivo. |
| Živiny (NPK) | Sondy predávané ako merače dusíka, fosforu a draslíka s rozhraním RS485. | Potrebujú napájanie 5 až 30 V a prevodník RS485. Výrobca DFRobot sám uvádza, že ich údaje sú iba orientačné. Spoľahlivý údaj dá laboratórny rozbor pôdy. [DFRobot – NPK sonda](https://wiki.dfrobot.com/sen0605/) |

</details>
