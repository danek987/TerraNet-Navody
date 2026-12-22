---
permalink: /clickup/
---

# ClickUp pre tím TerraNet

[Späť na úvod TerraNetu](../README.md)

Úlohy tímu sú v ClickUpe už pripravené. Nájdeš ich v priestore **TerraNet** v zozname **Úlohy**. Na nástenke vidíš, čo treba spraviť, na čom sa pracuje a čo je hotové. Vezmi si úlohu, presuň ju podľa postupu a na konci pridaj výsledok.

## Ako je ClickUp nastavený

| Čo | Ako to funguje |
|---|---|
| Stavy | **Na spravenie** → **Rozpracované** → **Hotovo** |
| Štítky | Skupina, ktorej úloha patrí: **hardvér**, **firmvér**, **web**. Úloha pre celý tím štítok nemá. |
| Riešiteľ | Jeden človek na úlohu. Ak robíte vo dvojici, druhého označ v komentári. |
| Termín | Dohodnite si ho v tíme a zadaj ho do úlohy. |
| Popis | Čo treba spraviť a riadok **Hotovo, keď …**, podľa ktorého vieš, že je úloha dokončená. |

## Prístup do tímu

<details markdown="block">
<summary><strong>Prijmi pozvánku a otvor nástenku</strong></summary>

1. Otvor pozvánku z e-mailu a prihlás sa do ClickUpu účtom s pozvanou adresou. Ak použiješ **Pokračovať s Googlom**, vyber Google účet s touto adresou.

   ![Prihlásenie do ClickUpu s možnosťou Pokračovať s Googlom](../snimky/clickup-ukazka/01_prihlasenie.png)

2. Vľavo v **Spaces** otvor priestor **TerraNet** a v ňom zoznam **Úlohy**. Jednotlivá položka je **Task**.

   ![Ľavý panel s priestormi a zoznamami a karty List a Board v ukážkovom pracovnom prostredí](../snimky/clickup-ukazka/02_orientacia.png)

3. Hore prepni na kartu **Nástenka**. Tie isté úlohy uvidíš ako karty v stĺpcoch podľa stavu. Karta **List** ich ukáže pod sebou.

   ![Nástenka so stĺpcami Na spravenie, Rozpracované a Hotovo](../snimky/clickup-ukazka/10_board.png)

</details>

<details markdown="block">
<summary><strong>Pozvi spolužiaka</strong> · pre správcu pracovného prostredia</summary>

1. V paneli ClickUpu otvor **Invite**. Prípadne klikni na názov pracovného prostredia a otvor **People → Invite people**.
2. Zadaj e-mail spolužiaka, vyber rolu **Member** a odošli pozvánku. Member uvidí priestor **TerraNet** aj všetky úlohy.

   ![Ukážková e-mailová adresa, rola Member a tlačidlo Send free invite](../snimky/clickup-ukazka/04_pozvanka.png)

[ClickUp Help – pozvánky do pracovného prostredia](https://help.clickup.com/hc/en-us/articles/6310498173079-Invite-people-to-your-Workspace)

</details>

## Práca s úlohou

<details markdown="block">
<summary><strong>Vezmi si úlohu</strong> · napríklad Pridať blokovú schému TerraNetu</summary>

1. Na nástenke otvor kartu v stĺpci **Na spravenie** a prečítaj si popis. Riadok **Hotovo, keď …** hovorí, čo má byť na konci odovzdané.
2. V **Assignees** vyber seba. V **Due date** nastav termín, na ktorom ste sa dohodli.

   ![Detail úlohy so zvýrazneným riešiteľom, termínom a podmienkou dokončenia](../snimky/clickup-ukazka/06_detail_ulohy.png)

</details>

<details markdown="block">
<summary><strong>Pridaj novú úlohu</strong> · keď v tíme vznikne nová práca</summary>

1. V zozname **Úlohy** klikni na **+ Add Task** a zadaj krátky názov, ktorý začína slovesom, napríklad **Otestovať snímač teploty**. Ulož ho cez **Save**.

   ![Rýchle pridanie úlohy v zozname cez riadok s tlačidlom Save](../snimky/clickup-ukazka/05_pridat_ulohu.png)

2. Otvor novú úlohu. Do popisu napíš, čo treba spraviť, a pridaj riadok **Hotovo, keď …**.
3. V **Tags** pridaj štítok skupiny: **hardvér**, **firmvér** alebo **web**. Nový štítok nevytváraj, ak sa na ňom tím nedohodol.

[ClickUp Help – vytvorenie úlohy](https://help.clickup.com/hc/en-us/articles/6309647350807-Create-a-task)

</details>

<details markdown="block">
<summary><strong>Začni pracovať</strong> · presuň kartu do Rozpracované</summary>

1. Na nástenke chyť svoju kartu a presuň ju zo stĺpca **Na spravenie** do **Rozpracované**. Nechaj ju tam, kým nebude výsledok skontrolovaný.
2. Stav môžeš zmeniť aj priamo v úlohe. Klikni na názov stavu a vyber **Rozpracované**. Šípka vedľa posunie úlohu do ďalšieho stavu.

   ![Stav Rozpracované so šípkou a fajkou v detaile úlohy](../snimky/clickup-ukazka/08_zmena_stavu.png)

Pri úlohe, ktorá mení súbory v repozitári, pokračuj [návodom na GitHub](../github/README.md).

[ClickUp Help – práca s nástenkou](https://help.clickup.com/hc/en-us/articles/6310080798615-Create-and-share-a-Board-view)

</details>

<details markdown="block">
<summary><strong>Napíš komentár, keď sa práca zasekne</strong></summary>

1. V detaile úlohy otvor **Comments**. Napíš `@` a vyber spolužiaka alebo mentora, ktorý vie pomôcť.
2. Napíš, čo potrebuješ, napríklad „Chýba mi rozhodnutie, kde budeme ukladať merania. Vieš to potvrdiť?“ Komentár odošli.

   ![Príklad komentára s označením spolužiaka a konkrétnou otázkou](../snimky/clickup-ukazka/07_komentar.png)

</details>

## Dokončenie úlohy v ClickUpe

<details markdown="block">
<summary><strong>Pridaj výsledok a zavri kartu</strong></summary>

1. V úlohe pridaj komentár s výsledkom. Pri zmene v repozitári prilož adresu zlúčeného pull requestu, napríklad „Schéma je v `README.md` na vetve `main`.“ Pri zapojení prilož video alebo fotku.

   ![Komentár v ClickUpe s odkazom na ukážkový pull request](../snimky/clickup-ukazka/09_odkaz_na_github.png)

2. Keď je splnené to, čo stojí v riadku **Hotovo, keď …**, presuň kartu do stĺpca **Hotovo**.

[ClickUp Help – presúvanie úloh na nástenke](https://help.clickup.com/hc/en-us/articles/6310080798615-Create-and-share-a-Board-view)

</details>
