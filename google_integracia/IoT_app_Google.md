---
title: IoT aplikácia v prostredí Google
---

# IoT aplikácia v prostredí Google

[Späť na úvod integrácie](./)

## Porovnanie cloudových riešení

> Názov Looker Studio v tomto prehľade označuje službu, ktorá sa dnes volá [Data Studio](https://docs.cloud.google.com/data-studio/welcome).

- Google Workspace
- Google Cloud + Firebase
- Zber, archivácia a vizualizácia údajov
- Minimálne prevádzkové náklady
<details><summary>Poznámky</summary>
Cieľom je porovnať dve technologické architektúry vhodné pre jednoduchý školský alebo výskumný IoT projekt.
</details>

***

# Požiadavky na aplikáciu
- Meranie teploty a relatívnej vlhkosti
- Niekoľko nezávislých meracích staníc
- Bezdrôtový prenos údajov
- Centrálne ukladanie meraní
- Historické údaje a časové rady
- Dashboard dostupný prostredníctvom internetu
<details><summary>Poznámky</summary>
Aplikácia má umožňovať vzdialené monitorovanie environmentálnych podmienok bez potreby vlastnej serverovej infraštruktúry.
</details>

***

# Hardvérová platforma
- Mikrokontrolér ESP32
- Senzor SHT31, BME280 alebo DHT22
- Integrované Wi-Fi pripojenie
- Periodické meranie veličín
- Prenos údajov prostredníctvom HTTPS
<details><summary>Poznámky</summary>
Hardvérová platforma je identická pre obidve alternatívy. Rozdiel spočíva v spracovaní údajov na strane servera.
</details>

***

# Alternatíva A – Google Workspace
- Google Apps Script – príjem údajov
- Google Sheets – ukladanie údajov
- Google Looker Studio – vizualizácia
- Google Drive – správa súborov
- Google Workspace – správa používateľov
<details><summary>Poznámky</summary>
Riešenie využíva existujúce služby Google Workspace. Nie je potrebné prevádzkovať samostatný aplikačný server.
</details>

***

# Architektúra Google Workspace

ESP32 + senzory

​          ↓ 

HTTPS / JSON
Google Apps Script

​          ↓

Google Sheets

​          ↓

Google Looker Studio



<details><summary>Poznámky</summary>
Apps Script spracuje HTTP požiadavku a pridá meranie do tabuľky. Looker Studio načítava údaje z tabuľky a vytvára dashboard.
</details>

***

# Google Apps Script
- Serverové prostredie JavaScript
- Publikovanie aplikácie ako webovej služby
- Spracovanie HTTP POST požiadaviek
- Validácia a autentifikácia meraní
- Zápis údajov do Google Sheets
<details><summary>Poznámky</summary>
Apps Script zabezpečuje funkciu jednoduchého REST endpointu. Prevádzka podlieha kvótam a nastaveniam školského účtu.
</details>

***

# Google Sheets
- Tabuľkové ukladanie meraní
- Jedno meranie predstavuje jeden riadok
- Čas, identifikátor stanice, teplota, vlhkosť
- Jednoduchá manuálna analýza údajov
- Export do CSV alebo XLSX
- Limit 10 miliónov buniek na súbor
<details><summary>Poznámky</summary>
Google Sheets nahrádza databázový systém. Pri dlhodobej prevádzke je vhodné údaje periodicky archivovať.
</details>

***

# Google Looker Studio
- Tvorba dashboardu bez programovania
- Časové rady a interaktívne grafy
- Filtrovanie podľa meracej stanice
- Výpočet štatistických ukazovateľov
- Zdieľanie prostredníctvom URL
<details><summary>Poznámky</summary>
Looker Studio umožňuje rýchlu tvorbu vizualizácií. Aktualizácia údajov nemusí prebiehať v reálnom čase. Verejné zdieľanie závisí od administrátorských nastavení.
</details>

***

# Google Workspace – výhody
- Nízka implementačná náročnosť
- Predpokladané nulové prevádzkové náklady
- Nepotrebuje cloudový fakturačný účet
- Minimum programovania
- Jednoduchá administrácia
- Rýchla tvorba funkčného prototypu
<details><summary>Poznámky</summary>
Riešenie je vhodné pre menšie experimenty, demonštračné aplikácie a študentské projekty.
</details>

***

# Google Workspace – nevýhody
- Obmedzená škálovateľnosť
- Kvóty Google Apps Script
- Obmedzená kapacita Google Sheets
- Oneskorená aktualizácia dashboardu
- Obmedzené možnosti vlastného rozhrania
- Závislosť od nastavení Workspace
<details><summary>Poznámky</summary>
Tabuľkový procesor nie je plnohodnotnou databázou. Pri vysokej frekvencii meraní môžu vzniknúť výkonnostné problémy.
</details>

***

# Alternatíva B – Google Cloud + Firebase
- Google Cloud Run – aplikačný backend
- Cloud Firestore – NoSQL databáza
- Firebase Hosting – webový hosting
- Firebase Authentication – autentifikácia
- Google Cloud Monitoring – monitorovanie
<details><summary>Poznámky</summary>
Riešenie využíva serverless cloudovú architektúru. Jednotlivé komponenty sú spravované cloudovým poskytovateľom.
</details>

***

# Architektúra Google Cloud + Firebase

ESP32 + senzory
↓ HTTPS / JSON
Google Cloud Run
↓
Cloud Firestore
↓
Firebase Hosting + webová aplikácia
<details><summary>Poznámky</summary>
Cloud Run spracúva merania a ukladá ich do Firestore. Webová aplikácia pristupuje k databáze prostredníctvom Firebase SDK a bezpečnostných pravidiel.
</details>

***

# Google Cloud Run
- Serverless aplikačné prostredie
- Podpora kontajnerov
- Implementácia REST API
- Python, FastAPI alebo Node.js
- Automatické škálovanie
- Možnosť škálovania na nulu
<details><summary>Poznámky</summary>
Cloud Run umožňuje prevádzkovať vlastný backend bez správy virtuálneho servera. Pri nečinnosti môže byť počet inštancií nulový.
</details>

***

# Cloud Firestore
- Dokumentová NoSQL databáza
- Ukladanie štruktúrovaných údajov
- Indexovanie a filtrovanie meraní
- Synchronizácia v reálnom čase
- Bezpečnostné pravidlá
- Automatické škálovanie
<details><summary>Poznámky</summary>
Každé meranie môže byť reprezentované samostatným dokumentom. Databáza podporuje efektívnejšie spracovanie údajov než tabuľkový procesor.
</details>

***

# Firebase Hosting
- Hosting statickej webovej aplikácie
- HTML, CSS a JavaScript
- Vizualizácia pomocou Chart.js
- Automatický HTTPS certifikát
- Bezplatná subdoména
- Vlastný dizajn dashboardu
<details><summary>Poznámky</summary>
Firebase Hosting poskytuje distribúciu frontendu. Aktualizáciu údajov zabezpečuje JavaScript prostredníctvom Firebase SDK alebo vlastného REST API.
</details>

***

# Google Cloud + Firebase – výhody
- Vysoká škálovateľnosť
- Plnohodnotný databázový systém
- Aktualizácia údajov v reálnom čase
- Flexibilný dizajn používateľského rozhrania
- Profesionálne vývojové postupy
- Možnosť automatizovaného nasadzovania
<details><summary>Poznámky</summary>
Architektúra umožňuje postupné rozširovanie aplikácie o ďalšie senzory, analytické nástroje a cloudové služby.
</details>

***

# Google Cloud + Firebase – nevýhody
- Vyššia implementačná náročnosť
- Potreba programovania backendu
- Potreba programovania frontendu
- Aktivácia cloudovej fakturácie
- Riziko prekročenia bezplatných kvót
- Komplexnejšia konfigurácia zabezpečenia
<details><summary>Poznámky</summary>
Aj pri využívaní bezplatných limitov Cloud Run vyžaduje fakturačný účet. Je potrebné monitorovať spotrebu a nastaviť rozpočtové upozornenia.
</details>

***

# Modelový scenár prevádzky
- Počet meracích staníc: 5
- Interval merania: 5 minút
- Počet meraní denne: 1 440
- Počet meraní mesačne: 43 200
- Počet meraní ročne: 525 600
- Štyri dátové položky na jedno meranie
<details><summary>Poznámky</summary>
Každé meranie obsahuje časovú značku, identifikátor stanice, teplotu a relatívnu vlhkosť. Mesačný objem je vypočítaný pre 30 dní.
</details>

***

# Kapacita Google Workspace
- Limit Google Sheets: 10 miliónov buniek
- Počet stĺpcov: 4
- Približne 2,1 milióna buniek ročne
- Teoretická kapacita približne 4,75 roka
- Odporúčaná pravidelná archivácia
<details><summary>Poznámky</summary>
Výpočet nezohľadňuje ďalšie stĺpce, pomocné hárky ani nevyužité bunky. Praktické výkonnostné limity môžu nastať podstatne skôr.
</details>

***

# Bezplatné limity Google Cloud
- Cloud Run: 2 milióny požiadaviek mesačne
- Firestore: 20 000 zápisov denne
- Firestore: 50 000 čítaní denne
- Firestore: 1 GiB úložného priestoru
- Firebase Hosting: 10 GB úložiska
<details><summary>Poznámky</summary>
Modelový scenár využíva 7,2 % dennej bezplatnej kvóty zápisov Firestore. Náklady závisia aj od čítania údajov, výpočtového času, prenosu a veľkosti databázy.
</details>

***

# Porovnanie technologického stacku
| Komponent      | Workspace     | Cloud + Firebase |
| -------------- | ------------- | ---------------- |
| Backend        | Apps Script   | Cloud Run        |
| Databáza       | Sheets        | Firestore        |
| Dashboard      | Looker Studio | HTML/JS          |
| Hosting        | Looker Studio | Firebase         |
| Jazyk backendu | JavaScript    | Python/JS        |
<details><summary>Poznámky</summary>
Obidve architektúry poskytujú rovnakú základnú funkcionalitu, ale využívajú rozdielne technológie a vývojové postupy.
</details>

***

# Porovnanie prevádzkových vlastností
| Vlastnosť       | Workspace | Cloud + Firebase |
| --------------- | --------- | ---------------- |
| Náročnosť       | Nízka     | Stredná          |
| Škálovateľnosť  | Obmedzená | Vysoká           |
| Reálny čas      | Obmedzený | Podporovaný      |
| Flexibilita     | Nižšia    | Vysoká           |
| Fakturačný účet | Nie       | Áno              |
<details><summary>Poznámky</summary>
Google Workspace minimalizuje implementačnú náročnosť. Google Cloud poskytuje väčšiu kontrolu nad aplikačnou architektúrou.
</details>

***

# Porovnanie nákladov
| Položka             | Workspace  | Cloud + Firebase |
| ------------------- | ---------- | ---------------- |
| Základná licencia   | 0 €        | 0 €              |
| Malý objem meraní   | 0 €        | Potenciálne 0 €  |
| Prekročenie kvót    | Obmedzenie | Spoplatnenie     |
| Akademické členstvo | Nepovinné  | Nepovinné        |
<details><summary>Poznámky</summary>
Nulové náklady nezahŕňajú hardvér, elektrickú energiu a internetové pripojenie. Google Cloud môže účtovať spotrebu nad rámec bezplatných limitov.
</details>

***

# Bezpečnosť aplikácie
- Šifrovaná komunikácia HTTPS
- Autentifikácia meracích staníc
- Validácia prijatých údajov
- Oddelenie oprávnení čítania a zápisu
- Ochrana pred neoprávnenými požiadavkami
- Pravidelné zálohovanie údajov
<details><summary>Poznámky</summary>
Verejný dashboard nesmie automaticky znamenať verejný zápis do databázy. Každá meracia stanica by mala mať vlastný autentifikačný údaj.
</details>

***

# Integrácia s GitHub Education
- Verzovanie firmvéru ESP32
- Verzovanie aplikačného backendu
- Správa zdrojového kódu dashboardu
- Dokumentácia projektu
- Automatizované testovanie
- CI/CD prostredníctvom GitHub Actions
<details><summary>Poznámky</summary>
GitHub môže slúžiť ako spoločná vývojová platforma pre obidve architektúry. Pri Apps Script je možné využiť nástroj clasp.
</details>

***

# Pedagogický potenciál
| Oblasť              | Workspace | Cloud + Firebase |
| ------------------- | --------- | ---------------- |
| Embedded systémy    | Áno       | Áno              |
| Sieťová komunikácia | Áno       | Áno              |
| Analýza údajov      | Áno       | Áno              |
| Databázové systémy  | Základy   | NoSQL            |
| Cloud computing     | Základy   | Pokročilé        |
<details><summary>Poznámky</summary>
Google Cloud poskytuje širšie možnosti výučby softvérového inžinierstva, cloudových technológií, databázových systémov a DevOps.
</details>

***

# Odporúčaný postup implementácie
1. Implementácia firmvéru ESP32
2. Vytvorenie prototypu v Google Workspace
3. Overenie spoľahlivosti meraní
4. Analýza prevádzkových požiadaviek
5. Prípadná migrácia do Google Cloud
6. Rozšírenie funkcionality aplikácie
<details><summary>Poznámky</summary>
Zachovanie spoločného JSON formátu a komunikačného protokolu umožňuje zmeniť backend bez zásadnej úpravy firmvéru meracích staníc.
</details>

***

# Záver
## Google Workspace
- Jednoduché experimenty a rýchle prototypovanie
- Minimálna implementačná náročnosť
## Google Cloud + Firebase
- Dlhodobé a rozšíriteľné aplikácie
- Vyššia flexibilita a pedagogická hodnota
<details><summary>Poznámky</summary>
Pre jednoduchý monitoring postačuje Google Workspace. Pre výučbu moderného softvérového inžinierstva alebo rozširovanie systému je vhodnejší Google Cloud + Firebase.
</details>

***

# Oficiálne zdroje
- [Google Workspace Education](https://edu.google.com/)
- [Apps Script](https://developers.google.com/apps-script)
- [Looker Studio](https://lookerstudio.google.com/)
- [Google Cloud Run](https://cloud.google.com/run)
- [Firebase](https://firebase.google.com/)
- [Google Cloud Free Tier](https://cloud.google.com/free)
- [Firebase Pricing](https://firebase.google.com/pricing)
<details><summary>Poznámky</summary>
Aktuálne kvóty, ceny a podmienky používania je potrebné overiť pred nasadením aplikácie.
</details>