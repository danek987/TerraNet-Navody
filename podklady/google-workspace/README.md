---
permalink: /podklady/google-workspace/
---

# Google Workspace

[Späť na podklady](../README.md)

Google Workspace je súbor online služieb Googlu na prácu so súbormi a spoluprácu. Tu si vyskúšaš, ako z troch hodnôt v **Google Tabuľkách** vznikne graf v **Google Sites** a ako doň pridať ďalší bod cez **Apps Script**. Na začiatok stačí prehliadač a Google účet, ktorý má prístup k týmto službám. Pri školskom účte sa dostupnosť služieb a možnosti zdieľania riadia nastaveniami školy. [Prehľad Google Workspace for Education](https://edu.google.com/workspace-for-education/editions/overview/)

## Ako putuje údaj zo sondy na web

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
      <span>Skript pridá riadok. Tabuľka z neho vykreslí bod v grafe. Sites graf zobrazí.</span>
    </div>
  </div>
</figure>

Schéma ukazuje plánovanú cestu. Pre prvú skúšku zadáš hodnoty ručne priamo do Tabuliek. Napríklad hodnota **42,5 % o 10:30** bude jeden riadok v tabuľke a jeden bod v grafe. [Zapojenie sondy](../meranie-pody/README.md) · [Prenos cez LoRa](../prenos-a-suciastky/README.md)

## 1. Vytvor tabuľku a čiarový graf

1. Otvor [Google Tabuľky](https://docs.google.com/spreadsheets/) a vytvor prázdnu tabuľku. Súbor pomenuj **TerraGuard – skúška** a hárok dole premenuj na **Merania**. Súbor nájdeš aj na [Disku Google](https://drive.google.com/).
2. Zadaj údaje z ukážky do buniek `A1:B4`. Stĺpec A nastav cez **Formát → Číslo → Čas**. V stĺpci B nechaj čísla, napríklad `42,5`, a jednotku `%` uveď v hlavičke.

   | Čas | Vlhkosť pôdy (%) |
   |---|---:|
   | 10:10 | 40,7 |
   | 10:20 | 41,8 |
   | 10:30 | 42,5 |

3. Označ stĺpce A a B a vyber **Vložiť → Graf**. V editore grafu vyber **Čiarový graf**, ponechaj rozsah `A:B` a nastav **Čas** na vodorovnú os a **Vlhkosť pôdy (%)** ako sériu. Rozsah celých stĺpcov zahrnie aj ďalšie riadky.

Ak sa hodnoty s desatinnou čiarkou správajú ako text, skontroluj miestne nastavenie tabuľky alebo použi desatinnú bodku podľa nastaveného regiónu. [Nastavenie regiónu tabuľky](https://support.google.com/docs/answer/58515?hl=en-001) · [Vytvorenie a úprava grafu](https://support.google.com/docs/answer/63824)

![Ukážkový čiarový graf. Vlhkosť stúpa zo 40,7 % o 10:10 na 42,5 % o 10:30.](ukazkovy-graf.png)

## 2. Vlož graf na stránku História

1. V [Google Sites](https://sites.google.com/) otvor skúšobný web. Ak treba, v paneli **Stránky** pridaj stránku **História**.
2. V pravom paneli vyber **Vloženie → Grafy**. Vyber tabuľku **TerraGuard – skúška**, označ svoj graf a klikni na **Vložiť**.
3. Klikni na **Zverejniť** a otvor zverejnenú adresu. Pri verejnom webe ju vyskúšaj v anonymnom okne. Pri školskom webe ju vyskúšaj cez účet s právom na prezeranie. Prístup k samotnému webu a prístup k vloženému obsahu sa nastavujú samostatne.
4. V tabuľke pridaj meranie `10:35` a `42,8`. Over, že pribudol bod v grafe v Tabuľkách, a potom obnov aj zverejnenú stránku Sites. Tento krok ukáže, či sa aktualizuje aj vložený graf.

[Prvé kroky v Google Sites s obrázkami](https://support.google.com/a/users/answer/9310491?hl=en) · [Vkladanie grafu](https://support.google.com/sites/answer/90569?hl=sk) · [Zverejnenie a zdieľanie](https://support.google.com/sites/answer/6372880?hl=sk)

## 3. Pridaj meranie cez Apps Script

V tej istej tabuľke otvor **Rozšírenia → Apps Script**. Vlož do editora tento kód, ulož ho, vyber funkciu `pridajSkusobneMeranie` a klikni na **Spustiť**. Pri prvom spustení skontroluj a potvrď prístup skriptu k tabuľke, ak si ho Google vyžiada.

```javascript
function pridajSkusobneMeranie() {
  const harok = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Merania');
  if (!harok) {
    throw new Error('Najprv premenuj hárok na Merania.');
  }

  const casAkoCastDna = (10 * 60 + 40) / (24 * 60);
  harok.appendRow([casAkoCastDna, 43.1]);
  harok.getRange(harok.getLastRow(), 1).setNumberFormat('hh:mm');
}
```

Po spustení pribudne riadok **10:40 | 43,1**. `appendRow` zapíše čas a vlhkosť do dvoch stĺpcov. Tabuľky ukladajú čas ako časť dňa a formát `hh:mm` ju zobrazí ako hodiny a minúty. Každé spustenie tohto skúšobného skriptu pridá jeden riadok s rovnakou hodnotou. [Skript pripojený k tabuľke](https://developers.google.com/apps-script/guides/bound) · [Funkcia appendRow](https://developers.google.com/apps-script/reference/spreadsheet/sheet#appendrowrowcontents)

## Ako pripojiť skutočné merania

Keď funguje cesta z tabuľky na web, dohodneme sa, aké údaje posiela prijímač. Na prvý prenos stačí identifikátor sondy, čas merania a hodnota vlhkosti. Overíme aj to, či školský účet umožní nasadiť a používať rozhranie na príjem meraní. Jedna možnosť je webová aplikácia v Apps Scripte, ktorá prijatý záznam skontroluje a pridá do tabuľky. Na stránke **História** potom uvidíme priebeh vlhkosti a na **Domov** môžeme zobraziť poslednú hodnotu s časom merania. [Webové aplikácie v Apps Scripte](https://developers.google.com/apps-script/guides/web) · [Spracovanie meraní v TerraNete](../spracovanie-udajov/README.md)
