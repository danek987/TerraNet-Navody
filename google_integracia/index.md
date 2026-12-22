---
title: TerraNet a Google Workspace
permalink: /google_integracia/
---

# TerraNet: od senzora po graf

[Pôvodný návod od Lukana](https://mlukan.github.io/TerraNet-Navody/google_integracia/)

[Späť na návody TerraNetu]({{ '/navody/' | relative_url }})

Tento návod ukazuje, ako ukladať merania teploty a relatívnej vlhkosti zo senzorov TerraNet do Google Sheets a zobrazovať ich v Data Studio (predtým Looker Studio). Prvý zápis overíte bez senzora pomocou pripravených testovacích údajov.

**Senzor TerraNet → HTTPS POST s JSON → Google Apps Script → Google Sheets → Data Studio**

Ukážka pracuje s teplotou a relatívnou vlhkosťou vzduchu. Formát správy pre pôdnu sondu je samostatný príklad. [Ukážka merania pôdy v TerraGuarde]({{ '/podklady/spracovanie-udajov/ukazka-merania/' | relative_url }})

## Praktický postup

<nav class="terranet-nav" aria-label="Praktický postup" markdown="block">

- [1. Nasadenie Apps Script a príprava tabuľky](apps-script.html)
- [2. Test zápisu údajov z terminálu](test-upload.html)
- [3. Vytvorenie reportu v Data Studio](looker-studio.html)

</nav>

Potrebujete účet Google s prístupom k Sheets, Apps Script a Data Studio. Na test z terminálu potrebujete Bash, `jq` a `curl`. Ak školský účet nepovoľuje webovú aplikáciu dostupnú bez prihlásenia, dohodnite možnosti nasadenia so správcom školy.

## Súvisiace informácie

- [IoT aplikácia v prostredí Google](IoT_app_Google.html) – porovnanie Google Workspace a Google Cloud + Firebase.
- [GitHub Education pre školy](github_pre_skoly.html) – možnosti zapojenia školy, pedagógov a študentov.
