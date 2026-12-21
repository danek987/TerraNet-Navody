---
title: Test odoslania meraní
---

# 2. Test zápisu do tabuľky

[Úvod integrácie](./) · [Späť: nasadenie Apps Script](apps-script.html) · [Ďalej: vizualizácia](looker-studio.html)

Stiahnite si [testovací Bash skript](app_script_test.bash) a [ukážkové merania](sample-measurements.json) do rovnakého priečinka. JSON súbor obsahuje iba pole meraní; skript ho vloží do poľa `data` a doplní `api_key`. Namiesto vzorky môžete použiť aj vlastný súbor s rovnakou štruktúrou.

V Bash zadajte adresu nasadenia z predošlého kroku a kľúč z vlastností Apps Script. Príkaz `read -s` nezobrazuje kľúč pri písaní a jeho hodnota sa neuloží do histórie príkazov.

```bash
export APPS_SCRIPT_URL='https://script.google.com/macros/s/VASE_NASADENIE/exec'
read -rsp 'API_KEY: ' API_KEY; printf '\n'
export API_KEY
bash app_script_test.bash sample-measurements.json
unset API_KEY
```

Očakávaná odpoveď pre priloženú vzorku:

```json
{"status":"success","rows_written":2}
```

V hárku `Measurements` skontrolujte hlavičku a dva nové riadky. Ak ste už pripojili report, obnovte údaje a zvoľte rozsah dátumov, ktorý zahŕňa **1. november 2026**. Pri ďalšom spustení sa tie isté riadky pridajú znova.

| Čo vidíte | Čo skontrolovať |
| --- | --- |
| `Unauthorized` | Kľúč v termináli sa musí zhodovať s `API_KEY` vo vlastnostiach nasadeného skriptu. |
| HTML namiesto JSON alebo chyba prístupu | Používate adresu `/exec` a nasadenie umožňuje prístup vášmu klientovi. |
| Chyba formátu alebo zápisu | Súbor je neprázdne pole, čas má sekundy a teplota aj vlhkosť sú čísla. Podrobnosti serverovej chyby nájdete v **Executions** v Apps Script. |
| Nové riadky v tabuľke, ale nie v grafe | Skontrolujte list, dátumový rozsah, filtre stanice a obnovu údajov v reporte. |

{% include integration-video.html file="app_script_test_data_studio_refresh_howto.mp4" title="Video: test zápisu cez Bash a obnova reportu" %}
