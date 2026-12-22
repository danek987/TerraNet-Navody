---
permalink: /podklady/google-workspace/
---

# Ako funguje Google Workspace

[Späť na podklady](../README.md)

Google Workspace je súbor online služieb Googlu na prácu so súbormi, komunikáciu a spoluprácu. Google účet určuje, ktoré súbory a služby má človek k dispozícii. Workspace for Education je verzia spravovaná školou. Škola môže pre svoje účty nastavovať dostupné služby a pravidlá zdieľania. Pre TerraGuard z toho využívame najmä ukladanie meraní, ich spracovanie a zobrazenie na webe. [Google Workspace for Education](https://edu.google.com/workspace-for-education/editions/overview/)

[Praktický návod na integráciu senzorov s Google Sheets a Data Studio]({{ '/google_integracia/' | relative_url }})

## Akú úlohu má každá služba

| Služba | Ako funguje | Kde sa hodí v TerraGuarde |
|---|---|---|
| **Google Disk (Drive)** | Uchováva súbory a spravuje prístup k nim. Tabuľka aj web majú na Disku vlastný súbor a pravidlá zdieľania. | Spoločný prístup k tabuľke meraní, webu a projektovým súborom. |
| **Google Tabuľky (Sheets)** | Ukladajú hodnoty do buniek. Z riadkov vedia počítať súhrny a vytvárať grafy. | História meraní a výpočet poslednej hodnoty pre každú sondu. |
| **Google Apps Script** | Spúšťa program napísaný v JavaScripte na serveroch Googlu. Skript môže čítať webové údaje a zapisovať do Tabuliek. | Príjem, kontrola a ukladanie meraní alebo pravidelné načítavanie údajov zo zdroja. |
| **Google Weby (Sites)** | Tvoria prezentačnú vrstvu. Stránka môže zobrazovať vložený graf, tabuľku alebo externý obsah. | **Domov** pre aktuálny stav, **História** pre grafy a záznamy. |
| **Google Formuláre (Forms)** | Zbierajú odpovede od ľudí a môžu ich ukladať do pripojenej tabuľky. | Ručné záznamy z terénu, napríklad poznámka o zalievaní či výmene sondy. |

[Úvod do Apps Scriptu](https://developers.google.com/apps-script/overview) · [Odpovede z Formulárov v Tabuľkách](https://support.google.com/docs/answer/2917686) · [Obsah, ktorý sa dá vložiť do Sites](https://support.google.com/sites/answer/90569?hl=sk)

## Ako putuje meranie zo sondy na web

<figure class="terranet-flow" aria-label="Plánovaná cesta merania zo sondy na web">
  <div class="terranet-flow-track">
    <div class="terranet-flow-node">
      <span>Na pozemku</span>
      <strong>Sonda a vysielač</strong>
      <span>Sonda odmeria vlhkosť. ESP32 prečíta hodnotu a LoRa ju odošle.</span>
    </div>
    <div class="terranet-flow-link">LoRa</div>
    <div class="terranet-flow-node">
      <span>Pri škole</span>
      <strong>Prijímač s ESP32</strong>
      <span>Prijme správu cez LoRa a pošle meranie cez Wi-Fi a internet.</span>
    </div>
    <div class="terranet-flow-link">Internet</div>
    <div class="terranet-flow-node">
      <span>V službách Google</span>
      <strong>Apps Script → Tabuľky → Sites</strong>
      <span>Skript môže pridať riadok. Tabuľka z neho vykreslí bod v grafe. Sites graf zobrazí.</span>
    </div>
  </div>
  <figcaption class="terranet-flow-next">Jedna z možností pre TerraGuard. Spôsob, akým bude prijímač odovzdávať merania, je ešte otvorený.</figcaption>
</figure>

Napríklad **42,5 % o 10:30 zo sondy 1** je jedna nameraná hodnota. Po uložení zodpovedá jednému riadku v tabuľke. V histórii sa zobrazí ako bod v grafe sondy 1. Na domovskej stránke môže byť tá istá hodnota zobrazená ako posledné meranie. [Zapojenie sondy](../meranie-pody/README.md) · [Prenos cez LoRa](../prenos-a-suciastky/README.md) · [Ukážka jedného merania v TerraGuarde](../spracovanie-udajov/ukazka-merania/README.md)

![Ukážkový čiarový graf. Vlhkosť stúpa zo 40,7 % o 10:10 na 42,5 % o 10:30.](ukazkovy-graf.png)

<figure>
  <img src="https://developers.google.com/static/codelabs/apps-script-fundamentals-5/img/45a3e8814ecb07fc.png" alt="Google Tabuľky s dátumami a číselnými hodnotami v stĺpcoch" width="1451" height="553" loading="lazy" decoding="async" style="max-width:100%;height:auto">
  <figcaption>V ukážke Googlu je vľavo dátum a v ďalších stĺpcoch sú výmenné kurzy. Merania TerraGuardu by mali podobný tvar s časom, sondou a vlhkosťou. <a href="https://developers.google.com/codelabs/apps-script-fundamentals-5">Zdroj snímky: Google Developers</a></figcaption>
</figure>

## Ako sa dajú údaje dostať do Tabuliek

| Možnosť | Ako funguje | Predpoklad |
|---|---|---|
| **Ručný zápis alebo import CSV** | Hodnoty sa zapíšu priamo do Tabuliek alebo sa načítajú zo súboru. | Vhodné pre skúšobné údaje a jednorazovo prenesené historické merania. |
| **Google Formuláre** | Každé odoslanie formulára môže pridať odpoveď do pripojenej tabuľky. | Záznam vypĺňa človek, napríklad pri údržbe sondy. [Ukladanie odpovedí](https://support.google.com/docs/answer/2917686) |
| **Prijímač alebo počítač pošle meranie do Apps Scriptu** | Webová aplikácia Apps Script prijme požiadavku HTTP POST. Skript spracuje obsah a zapíše riadok. | Zariadenie má internet a môže použiť zvolený spôsob prístupu. Zapisovanie má byť dostupné iba oprávnenému zdroju. [Webové aplikácie](https://developers.google.com/apps-script/guides/web) |
| **Apps Script si údaje vyžiada** | Skript sa spustí v nastavenom intervale, načíta údaje napríklad vo formáte JSON a doplní tabuľku. | Meranie už musí byť dostupné cez webové rozhranie API. [Prístup k externému API](https://developers.google.com/apps-script/guides/services/external) · [Časové spúšťače](https://developers.google.com/apps-script/guides/triggers/installable) |
| **Program zapisuje cez Google Sheets API** | Vlastný program, napríklad na notebooku pripojenom k prijímaču, cez rozhranie Google pridá hodnoty do tabuľky. | Program má nastavené prihlásenie a povolenie na zápis. [Google Sheets API](https://developers.google.com/workspace/sheets/api/reference/rest/v4/spreadsheets.values/append) |

Apps Script má limity na počet a dĺžku spustení. Pri výbere záleží aj na počte sond, intervale meraní a na tom, či musí prijímač údaje podržať pri výpadku internetu. Lokálny CSV súbor na notebooku alebo databáza na vlastnom serveri sú ďalšie možnosti ukladania. [Limity Apps Scriptu](https://developers.google.com/apps-script/guides/services/quotas) · [CSV a SQLite v podkladoch TerraNetu](../spracovanie-udajov/README.md)

<figure>
  <img src="https://developers.google.com/static/codelabs/apps-script-fundamentals-1/img/5d653a69a0897adf.png" alt="Ukážka funkcie v Apps Scripte, ktorá pracuje s Google Tabuľkami" width="1280" height="315" loading="lazy" decoding="async" style="max-width:100%;height:auto">
  <figcaption>Funkcia na snímke používa službu <code>SpreadsheetApp</code> na prácu s tabuľkou. Skript pre TerraGuard by cez túto službu zapisoval prijaté merania. <a href="https://developers.google.com/codelabs/apps-script-fundamentals-1#3">Zdroj snímky: Google Developers</a></figcaption>
</figure>

## Čo môže zobrazovať TerraGuard

| Obsah | Možnosti zobrazenia |
|---|---|
| **Posledné meranie na Domove** | Súhrnný hárok môže pre každú sondu ukázať poslednú hodnotu a jej čas. Na vlastné informačné karty sa dá do Sites vložiť webová aplikácia vytvorená cez Apps Script. [Vkladanie webovej aplikácie](https://developers.google.com/apps-script/guides/web#embedding_your_web_app_in_google_sites) |
| **Graf a záznamy v Histórii** | Sites môže zobraziť graf z Tabuliek, vybraný hárok alebo oboje. Graf ukazuje vývoj, tabuľka ukazuje presné zaznamenané hodnoty. [Vkladanie tabuliek a grafov](https://support.google.com/sites/answer/90569?hl=sk) |
| **Prehľad s filtrami** | Data Studio umožňuje vytvoriť zostavu s výberom sondy či obdobia a vložiť ju do Sites. Je to možnosť pre rozsiahlejší prehľad. [Google Data Studio](https://docs.cloud.google.com/data-studio/welcome) · [Vloženie zostavy](https://docs.cloud.google.com/data-studio/embed-a-report) |

<figure>
  <a href="https://content.bluehost.com/bluehost/img/bh-portal/email_tab/gws-sites-insert-google-files.png"><img src="https://content.bluehost.com/bluehost/img/bh-portal/email_tab/gws-sites-insert-google-files.png" alt="Panel Insert v Google Sites s možnosťami Sheets, Forms a Charts" width="275" height="925" loading="lazy" decoding="async" style="max-width:100%;width:auto;height:auto;max-height:640px"></a>
  <figcaption>Panel <strong>Vloženie</strong> v editore Sites. Voľby <strong>Sheets</strong> a <strong>Charts</strong> sprístupňujú na webe tabuľku alebo samotný graf. <a href="https://www.bluehost.com/help/article/bh-gws-how-to-use-google-site">Zdroj snímky: Bluehost</a> · <a href="https://support.google.com/sites/answer/90569?hl=sk">Pomocník Google Sites</a></figcaption>
</figure>

## Zdieľanie a čerstvosť údajov

**Prístup k webu, grafu a zápisu sú samostatné veci.** Návštevník potrebuje vidieť publikovaný web aj vložený graf. Členovia tímu, ktorí upravujú web alebo tabuľku, potrebujú príslušné práva. Prijímač alebo program potrebuje povolenie posielať údaje do zvoleného rozhrania. Možnosť verejne zdieľať web, graf či rozhranie závisí od nastavení školského účtu. [Zverejnenie a zdieľanie webu](https://support.google.com/sites/answer/6372880?hl=sk) · [Prístup k vloženému obsahu](https://support.google.com/sites/answer/90569?hl=sk)

**Čas merania a čas zobrazenia sa môžu líšiť.** Sonda napríklad odmeria hodnotu o 10:30, prijímač ju odošle neskôr a graf ju ukáže po načítaní nových údajov. Čas posledného merania pri hodnote preto návštevníkovi povie, aký starý je zobrazený údaj.
