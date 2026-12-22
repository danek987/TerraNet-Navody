---
title: Google Apps Script a Google Sheets
---

# 1. Príjem a ukladanie meraní

[Úvod integrácie](./) · [Ďalej: test zápisu](test-upload.html)

## Pripravte tabuľku a skript

1. Vytvorte vyhradenú testovaciu tabuľku v Google Sheets. V nastaveniach tabuľky nastavte časové pásmo zdroja meraní (napríklad `Europe/Bratislava`). Identifikátor tabuľky je časť jej adresy medzi `/d/` a ďalším `/`.
2. V tabuľke otvorte **Rozšírenia → Apps Script**. Do `Code.gs` vložte [ukážkový Apps Script](sample_apps_script.js) a projekt uložte.
3. V **Project Settings → Script properties** vytvorte `SPREADSHEET_ID` s identifikátorom tabuľky a `API_KEY` s náhodným tajným kľúčom. Rovnaký kľúč použije testovací klient alebo zariadenie. Kľúč nedávajte do firmvéru zverejneného na GitHube, Markdownu ani videa.
4. Hárok `Measurements` aj hlavičku skript vytvorí pri prvom úspešnom zápise. Ak hárok pripravujete ručne, zachovajte poradie stĺpcov `senzor`, `cas`, `teplota`, `vlhkost`.

## Nasaďte webovú aplikáciu

1. Vyberte **Deploy → New deployment → Web app**.
2. Ako **Execute as** vyberte svoj účet (**Me**). Ak má senzor zapisovať bez prihlásenia do Google, pri **Who has access** vyberte **Anyone**, len ak to pravidlá školy povoľujú. Skript v tomto režime overuje kľúč pri každom zápise; samotnú tabuľku nezverejňujte.
3. Potvrďte oprávnenia a skopírujte adresu nasadenia končiacu na `/exec`. Adresa `/dev` je určená pre editorov skriptu. Po úprave kódu vytvorte novú verziu cez **Deploy → Manage deployments** a aktualizujte nasadenie.

{% include integration-video.html file="google_sheets_app_script_setup_howto.mp4" title="Video: nasadenie Apps Script pre Google Sheets" %}

## Formát meraní

Klient posiela HTTPS `POST` s `Content-Type: application/json`. Telo obsahuje `api_key` a neprázdne pole `data`. Každá položka sa uloží ako jeden riadok. Pole `cas` je miestny čas bez offsetu vo formáte `YYYY-MM-DD HH:mm:ss`; skript ho interpretuje v časovom pásme tabuľky.

```json
{
  "api_key": "<vas-kluc>",
  "data": [
    {"senzor": 1, "cas": "2026-11-01 12:00:00", "teplota": 19.6, "vlhkost": 52}
  ]
}
```

`senzor` je kladný celočíselný identifikátor, `teplota` je číslo v °C a `vlhkost` je relatívna vlhkosť v rozsahu 0–100 %. Klient má nasledovať presmerovanie pri načítaní odpovede a kontrolovať pole `status`, nielen stav HTTP. Zápis pridáva riadky bez kontroly duplicít; automatické zopakovanie už spracovanej požiadavky preto môže vytvoriť duplicity. Notebook alebo senzor musí používať rovnaké časové pásmo ako tabuľka; pri prechode na zimný čas môže byť miestna časová značka nejednoznačná.

Oficiálne zdroje: [Webové aplikácie Apps Script](https://developers.google.com/apps-script/guides/web), [presmerovanie Content Service](https://developers.google.com/apps-script/guides/content), [kvóty Apps Script](https://developers.google.com/apps-script/guides/services/quotas).
