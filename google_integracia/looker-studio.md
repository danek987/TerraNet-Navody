---
title: Vizualizácia v Data Studio
---

# 3. Vizualizácia meraní v Data Studio

[Úvod integrácie](./) · [Späť: test zápisu](test-upload.html)



## Pripojte zdroj údajov

1. Najprv [zapíšte testovacie merania](test-upload.html), aby mal hárok hlavičku a vzorové hodnoty.
2. V [Data Studio](https://datastudio.google.com/) vytvorte report a cez **Add data** zvoľte konektor **Google Sheets**. Vyberte svoju tabuľku a hárok `Measurements`; prvý riadok použite ako hlavičku a pridajte zdroj do reportu. Tento krok nie je potrebný, ak vstúpite do Data Studia priamo ze z hárku **Google Sheets** cez **Extensions > Data Studio > Create report**. Video na konci tejto stránky ukazuje práve tento zjednodušený postup.
3. Vo vlastnostiach zdroja nastavte `cas` na **Date & Time**, `senzor` používajte ako dimenziu (nie súčet identifikátorov) a `teplota` aj `vlhkost` nastavte ako čísla. Vlhkosť už vstupuje v rozsahu 0–100, preto pole nepretypujte na percento očakávajúce hodnoty 0–1.

## Zostavte grafy a filtre

1. Pre teplotu pridajte **Time series**. Zvoľte `cas` ako časovú dimenziu a `teplota` ako metriku s agregáciou **Average**. Na zobrazenie jednotlivých meraní nastavte časovú granularitu, ktorá zachová ich interval (pri vzorke najviac 15 minút); väčšie intervaly zobrazia priemer.
2. Pridajte druhý časový graf s rovnakou dimenziou a priemerom `vlhkost`. Osi označte `°C` a `%`, aby boli jednotky zrozumiteľné.
3. Pridajte ovládací prvok rozsahu dátumov a rozbaľovací filter podľa `senzor`. Pri viacerých staniciach môžete použiť `senzor` aj ako dimenziu rozkladu, aby sa ich údaje nezliali do jedného priemeru.

## Overte zmeny a zdieľajte report

- Overte, že sa zobrazujú oba záznamy zo vzorky pre **1. november 2026**, a porovnajte hodnoty s tabuľkou.
- Po ďalšom zápise použite **Refresh data** a skontrolujte filtre. Konektor môže údaje dočasne držať vo vyrovnávacej pamäti; report nie je živý v reálnom čase.
- Pri zdieľaní skontrolujte prístup k reportu aj režim prihlasovacích údajov zdroja. Prístup na čítanie reportu nevyžaduje zverejnenie kľúča ani právo zapisovať do tabuľky.

{% include integration-video.html file="googles_sheets_data_studio_setup_howto.mp4" title="Video: vytvorenie reportu z Google Sheets" %}

Oficiálny zdroj: [Pripojenie Google Sheets k Data Studio](https://docs.cloud.google.com/data-studio/connect-to-google-sheets).
