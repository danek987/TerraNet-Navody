---
permalink: /podklady/google-workspace/
---

# Google Workspace

[Späť na podklady](../README.md)

Google Workspace je súbor online služieb na ukladanie súborov, komunikáciu a spoločnú prácu. Cez Google účet sa v prehliadači dostaneš napríklad k Disku, Dokumentom, Tabuľkám alebo Sites. Viacerí ľudia môžu pracovať v tom istom súbore, ak im ho sprístupníš. Google Workspace for Education je verzia pre školy, v ktorej dostupnosť služieb a možnosti zdieľania závisia aj od nastavení školy. [Prehľad Google Workspace for Education](https://edu.google.com/workspace-for-education/editions/overview/)

## Ktoré nástroje potrebujeme

| Nástroj | Na čo slúži |
|---|---|
| Google Disk (Drive) | Uchováva súbory a umožňuje nastaviť, kto ich môže zobraziť alebo upravovať. |
| Google Tabuľky (Sheets) | Ukladajú hodnoty do riadkov a stĺpcov. Z vybraných stĺpcov vieš vytvoriť graf. |
| Google Sites | Umožňuje vytvoriť web v prehliadači a vložiť doň graf z Tabuliek. |
| Google Apps Script | Spúšťa JavaScript na serveroch Google. Hodí sa, keď chceš údaje načítať alebo zapisovať automaticky. |

[Úvod do Google Apps Scriptu](https://developers.google.com/apps-script/overview)

Pri práci s meraniami sa údaje najprv zapíšu do Google Tabuliek. Z tabuľky vytvoríš graf, ktorý potom vložíš do Google Sites.

## Čo potrebuješ na začiatok

- Google účet s prístupom k **Google Tabuľkám** a **Google Sites**. Pre školský projekt sa prihlás školským účtom, aby si zistil, aké možnosti ponúka.
- Skúšobnú tabuľku, v ktorej máš v prvom riadku názvy stĺpcov a každé meranie zaberá jeden riadok.
- Google Site, ktorý môžeš upravovať a publikovať pre zamýšľaných návštevníkov. Pri tímovej práci nastav členom prístup k tabuľke aj k editoru webu podľa ich úlohy.

## Prvý graf v Google Sites

1. V [Google Tabuľkách](https://docs.google.com/spreadsheets/) založ prázdnu tabuľku. Prepíš do nej napríklad tieto skúšobné hodnoty. Čas zadaj ako čas a hodnotu ako číslo.

   | Čas | Vlhkosť pôdy (%) |
   |---|---:|
   | 10:10 | 40,7 |
   | 10:20 | 41,8 |
   | 10:30 | 42,5 |

2. Označ oba stĺpce vrátane hlavičiek. Vyber **Vložiť → Graf** a v nastaveniach zvoľ čiarový graf. Čas má byť na vodorovnej osi a vlhkosť na zvislej. [Vytvorenie grafu v Tabuľkách](https://support.google.com/docs/answer/63824)
3. V [Google Sites](https://sites.google.com/) otvor alebo vytvor skúšobný web. Na vybranej stránke klikni na **Vložiť → Grafy**, vyber tabuľku a jej graf. Potom použi **Publikovať**. [Vloženie grafu do Google Sites](https://support.google.com/sites/answer/90569)
4. Otvor publikovanú adresu a over prístup k stránke aj k vloženému grafu. Pri verejnom webe skús anonymné okno. Pri webe pre tím použi účet, ktorý má web iba prezerať. Ak je stránka viditeľná a graf chýba, skontroluj prístup k vloženému obsahu. [Publikovanie a zdieľanie webu](https://support.google.com/sites/answer/6372880) · [Prístup k vloženému obsahu](https://support.google.com/sites/answer/90569)
5. Pridaj do tabuľky nový riadok, napríklad `10:40` a `43,1`. Skontroluj, že rozsah grafu zahŕňa nový riadok. Obnov publikovanú stránku a pozri, kedy sa ukáže nový bod.

## Ako pridať automatický zápis

Keď funguje zápis do tabuľky a zobrazenie grafu, môžeš v Tabuľkách otvoriť **Rozšírenia → Apps Script**. Na prvý pokus stačí skript, ktorý pridá jeden riadok, keď ho spustíš ručne. Over, či má školský účet prístup k Apps Scriptu a či skript môže zapisovať do tabuľky. Ak treba neskôr pravidelne načítavať údaje zo zdroja, skript sa dá spúšťať podľa časového plánu. [Práca s Tabuľkami v Apps Scripte](https://developers.google.com/apps-script/guides/sheets) · [Časové spúšťače](https://developers.google.com/apps-script/guides/triggers/installable)
