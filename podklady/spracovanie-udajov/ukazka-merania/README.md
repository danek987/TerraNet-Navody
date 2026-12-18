---
permalink: /podklady/spracovanie-udajov/ukazka-merania/
---

# Od merania po zobrazenie v TerraGuarde

[Späť na spracovanie údajov](../README.md) · [Ako funguje Google Workspace](../../google-workspace/README.md)

Predstavme si, že **sonda 1 o 10:30 namerala vlhkosť pôdy 42,5 %**. Toto je jedna možná cesta tejto hodnoty na web.

## Cesta jedného merania

1. **Sonda meria.** Vysielač pošle hodnotu cez LoRa. Prijímač ju môže cez Wi-Fi poslať ďalej do služby Apps Script.
2. **Apps Script spracuje údaj.** Overí identifikátor sondy, čas a hodnotu. Platné meranie môže zapísať do Google Tabuliek.
3. **Google Tabuľky uchovajú meranie.** V tabuľke pribudne jeden riadok.

   | Sonda | Čas merania | Vlhkosť pôdy |
   |---|---|---:|
   | 1 | 10:30 | 42,5 % |

4. **TerraGuard zobrazí údaj v Google Sites.** Na stránke **Domov** môže byť posledné meranie sondy 1 s časom. Na stránke **História** sa rovnaká hodnota ukáže ako bod v grafe a môže sa zobraziť aj medzi záznamami.

![Ukážkový graf vlhkosti pôdy. Bod o 10:30 má hodnotu 42,5 %.](../../google-workspace/ukazkovy-graf.png)

Hodnoty sú ukážkové. Pri prvom grafe môžu byť v tabuľke zadané ručne. Spôsob automatického príjmu zo sondy ešte treba overiť.
