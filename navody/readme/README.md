---
permalink: /navody/readme/
---

# Ako napísať README

[Späť na návody](../README.md)

## Čo je README

`README.md` je úvodný súbor projektu. Ulož ho do hlavného priečinka repozitára, aby ho GitHub zobrazil pod zoznamom súborov. Prípona `.md` znamená, že text je písaný v Markdowne. Pomocou jednoduchých značiek v ňom vytvoríš nadpisy, zoznamy a odkazy. [GitHub Docs – o súbore README](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)

Na začiatok stačia tieto informácie:

- **O projekte** – ako sa volá a čo robí.
- **Súbory a priečinky** – kde je kód, dokumentácia alebo ukážkové dáta.
- **Spustenie** – čo treba nainštalovať a ako si vyskúšať to, čo už funguje.
- **Stav projektu** – čo je hotové a čo je ešte plánované. Podľa potreby pridaj autorov alebo odkazy na podklady.

## README zo skutočných projektov

- Príklad stromu priečinkov, tabuľky súčiastok a zapojenia ESP32. [Soil Condition Monitor](https://github.com/ansah-joshua/Soil-Condition-Monitor#project-structure)
- Príklad opisu, ako merania prejdú medzi dvoma ESP32 a potom do Google Tabuliek. Nájdeš tam aj ukážku prenášaných údajov. [Smart Greenhouse Monitoring System](https://github.com/Dama-27/GreenHouse_project#data-flow-and-format)

## Ukážka zápisu README

Takto môže vyzerať obsah súboru `README.md` pre jednoduchý web so školským rozvrhom. V ukážke vidíš priamo zápis v Markdowne.

````markdown
# Školský rozvrh

Jednoduchá webová stránka, ktorá zobrazuje rozvrh jednej triedy.

## Spustenie

Stiahni repozitár a otvor súbor index.html v prehliadači.

## Súbory projektu

```text
skolsky-rozvrh/
├── README.md          – úvod k projektu
├── index.html         – stránka s rozvrhom
└── css/
    └── style.css      – vzhľad stránky
```

## Stav projektu

Týždenný rozvrh je hotový. Prepínanie medzi triedami je plánované.
````

## Ďalšie odkazy

- Upraviteľná šablóna s náhľadom výsledku. [Make a README](https://www.makeareadme.com/#template)
- Hotové README z rôznych projektov. [Awesome README](https://github.com/matiassingers/awesome-readme)
- Príklad stromu súborov a priečinkov v skutočnom repozitári. [Project Template](https://github.com/rodrigo-j-goncalves/project-template)
- Prehľad značiek s ukážkami zápisu aj výsledku. [GitHub Docs – základy Markdownu](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)

## Markdown v praxi

| Zápis v súbore | Výsledok |
|---|---|
| `# Školský rozvrh` | Hlavný nadpis |
| `## Spustenie` | Nadpis sekcie |
| `**Dôležité**` | **Dôležité** |
| `*Poznámka*` | *Poznámka* |
| `- Prvá položka` | Odrážka |
| `1. Prvý krok` | Položka očíslovaného zoznamu |
| `[Otvoriť rozvrh](index.html)` | Odkaz na súbor v tom istom priečinku |
| `![Náhľad rozvrhu](obrazky/rozvrh.png)` | Obrázok s opisom pre čítačky obrazovky |

Jedna spätná úvodzovka na každej strane zvýrazní názov súboru alebo krátky príkaz, napríklad `index.html`. Strom priečinkov alebo viacriadkový kód vlož medzi dva riadky s tromi spätnými úvodzovkami. Vďaka tomu zostanú čiary a medzery zarovnané.

### Tabuľka

Znak `|` oddeľuje stĺpce. Riadok s `---` oddeľuje hlavičku od údajov. Zápis `---:` zarovná stĺpec doprava, čo sa hodí pri číslach. Pred tabuľkou nechaj prázdny riadok.

```markdown
| Predmet | Počet hodín |
| --- | ---: |
| Matematika | 4 |
| Informatika | 2 |
```

| Predmet | Počet hodín |
| --- | ---: |
| Matematika | 4 |
| Informatika | 2 |

Ak chceš zobraziť samotný znak `|` v bunke, napíš `\|`.

### Zoznam úloh

Použi `[x]` pri hotovej položke a `[ ]` pri otvorenej. Pred hranatými zátvorkami je pomlčka a medzera.

```markdown
- [x] Pridať týždenný rozvrh
- [ ] Doplniť prepínanie tried
```

- [x] Pridať týždenný rozvrh
- [ ] Doplniť prepínanie tried

### Citácia a vnorený zoznam

Znak `>` zvýrazní citáciu alebo poznámku. Odsadená odrážka patrí pod položku o úroveň vyššie.

```markdown
> Rozvrh sa počas roka môže meniť.

- Pondelok
  - Matematika
  - Informatika
```

> Rozvrh sa počas roka môže meniť.

- Pondelok
  - Matematika
  - Informatika

### Blok kódu

Napíš tri spätné úvodzovky pred ukážku aj za ňu. Za prvú trojicu môžeš pridať názov jazyka, napríklad `html`. GitHub potom zvýrazní jeho syntax. Pre strom súborov použi `text`.

````markdown
```html
<h1>Školský rozvrh</h1>
```
````

```html
<h1>Školský rozvrh</h1>
```

Ďalšie možnosti formátovania vrátane zarovnania stĺpcov a formátovania kódu opisuje dokumentácia GitHubu. [Tabuľky](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-tables) · [Bloky kódu](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-and-highlighting-code-blocks)

## Ako uložiť README cez GitHub

V tímovom repozitári vytvor vetvu z `main`, napríklad `docs/readme`. Otvor existujúci súbor cez ceruzku alebo použi **Add file → Create new file** a zadaj názov `README.md`. Na karte **Preview** skontroluj nadpisy, odkazy a strom súborov. Ulož zmenu cez **Commit changes** a otvor pull request do `main`, aby ju spolužiak mohol skontrolovať. [Postup v prehliadači](../../github/README.md) · [Postup v termináli](../../github/terminal/README.md)

### Ako vytvoriť podpriečinok

1. Otvor svoju vetvu a klikni na **Add file → Create new file**.
2. Do poľa pre názov súboru napíš `docs/obrazky/README.md`. Lomka `/` oddeľuje priečinky. V tomto príklade bude priečinok `obrazky` v priečinku `docs`.
3. Do súboru napíš krátky popis toho, čo bude v priečinku, a ulož ho cez **Commit changes**.

Priečinok sa v repozitári zobrazí po uložení prvého súboru. [Vytvorenie súboru a podpriečinkov na GitHube](https://docs.github.com/en/repositories/working-with-files/managing-files/creating-new-files)
