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

## Krátky príklad README

Toto je celý príklad pre jednoduchý web so školským rozvrhom. Názvy priečinkov si uprav podľa vlastného projektu.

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

## Odkazy a príklady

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

## Ako uložiť README cez GitHub

V tímovom repozitári vytvor vetvu z `main`, napríklad `docs/readme`. Otvor existujúci súbor cez ceruzku alebo použi **Add file → Create new file** a zadaj názov `README.md`. Na karte **Preview** skontroluj nadpisy, odkazy a strom súborov. Ulož zmenu cez **Commit changes** a otvor pull request do `main`, aby ju spolužiak mohol skontrolovať. [Postup v prehliadači](../../github/README.md) · [Postup v termináli](../../github/terminal/README.md)
