---
permalink: /podklady/google-workspace/
---

# Google Workspace pre TerraGuard

[Späť na podklady](../README.md) · [Spracovanie údajov zo senzorov](../spracovanie-udajov/README.md)

Priebežné poznámky k tomu, ako dostať meranie vlhkosti pôdy do grafu na TerraGuarde.

## Čo z Google Workspace použijeme

Google Workspace for Education je súbor služieb Google pre školy. Pre TerraGuard potrebujeme najmä tieto tri nástroje. [Prehľad Google Workspace for Education](https://edu.google.com/workspace-for-education/editions/overview/)

| Nástroj | Úloha v TerraGuarde |
|---|---|
| Google Tabuľky (Sheets) | Každé meranie uložíme ako riadok a z hodnôt vytvoríme graf. |
| Google Sites | Na stránke **História** zobrazíme graf. Na stránke **Domov** budeme skúšať zobrazenie poslednej hodnoty a času merania. |
| Google Apps Script | Pomocou JavaScriptu vyskúšame automatický zápis do tabuľky. |

[Úvod do Apps Scriptu](https://developers.google.com/apps-script/overview)

## Čo ukázali učiteľove pokusy

Všetky tri stránky sa 18. 12. 2026 otvorili bez prihlásenia.

- Prvá stránka bola podľa svojho popisu vytvorená cez súkromný Google účet. [Skúšobná stránka IT Creativity Lab](https://sites.google.com/view/itlab6sostrv/domov)
- Pri druhom pokuse učiteľ uviedol tok **Open-Meteo (JSON) → Google Tabuľky → graf v Google Sites**. Aktuálna stránka uvádza údaje zo stanice SHMÚ v Rožňave a obsahuje vložený graf z Google Tabuliek. [RVTemp](https://sites.google.com/view/sostrv-dynamic/domov)
- MeteoNet zobrazuje vývoj teploty, čas posledného merania SHMÚ a údaj o kontrole každých 60 sekúnd. Čas posledného merania pomáha rozlíšiť, či graf ukazuje čerstvý údaj. Podobný údaj chceme zobrazovať aj v TerraGuarde. [MeteoNet](https://sites.google.com/view/meteonet-sostrv/domov)

## Prvý pokus na školskom účte

1. V Google Tabuľkách vytvor skúšobnú tabuľku s údajmi nižšie. Čas zadaj ako čas a vlhkosť ako číslo. Z oboch stĺpcov sprav čiarový graf.
2. V testovacom Google Sites na stránke **História** cez **Vložiť → Grafy** vyber graf z tabuľky a publikuj stránku. [Vkladanie grafov do Google Sites](https://support.google.com/sites/answer/90569)
3. Over, či sa dá publikovaná stránka otvoriť v anonymnom okne a či sa načíta aj graf. Zapíš výsledok pre stránku aj graf. [Publikovanie a zdieľanie Google Sites](https://support.google.com/sites/answer/6372880)
4. Pridaj do tabuľky riadok s časom 10:40 a hodnotou 43,1. Skontroluj, či rozsah údajov grafu zahŕňa aj nový riadok. Otvor publikovanú stránku a zapíš, kedy sa nový bod objavil po obnovení stránky. Ak sa neobjaví, zapíš, ako dlho si čakal.
5. Keď funguje ručný zápis, skús v tabuľke **Rozšírenia → Apps Script** a pridaj jeden príkladový záznam skriptom. Daniil môže do svojej podstránky doplniť, ako sa hodnota z ukážkovej správy dostala do riadka tabuľky a následne do grafu.

| Čas merania | Vlhkosť pôdy (%) |
|---|---:|
| 10:10 | 40,7 |
| 10:20 | 41,8 |
| 10:30 | 42,5 |

Hodnoty sú vymyslené. Formát správy zo skutočnej sondy ešte treba dohodnúť.

## Výsledky skúšok

Po každej skúške doplň dátum, použitý typ účtu, výsledok a prípadne odkaz na ukážku alebo text chyby.

| Skúška | Výsledok |
|---|---|
| Zo školského účtu sa dá vytvoriť tabuľka a publikovať testovacia stránka. | Overíme. |
| Stránka aj vložený graf sú viditeľné bez prihlásenia. | Overíme. |
| Nový riadok sa zobrazí v grafe. | Overíme a zapíšeme oneskorenie. |
| Na školskom účte sa dá spustiť Apps Script a zapísať skúšobné meranie. | Overíme. |
