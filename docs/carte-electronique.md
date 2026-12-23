---
layout: default
title: "Carte électronique"
description: "Photos de la carte principale, composants visibles et cartographie des pads à réaliser."
permalink: /docs/carte-electronique.html
eyebrow: "Matériel"
---

## Vue générale

**[Photo]** La carte porte le texte **PAWBBY-CatLitterBox-Main**. On y distingue un MCU QFP, un module radio identifié comme **WBR3** par les documents FCC, un connecteur FPC, un petit connecteur blanc à 4 broches, le repère **JP11**, un buzzer rond et plusieurs pads de test.

### Vue générale de la carte

![Vue générale de la carte principale Pawbby](../assets/images/pcb-overview.jpg)

*Photo fournie par le propriétaire, métadonnées sensibles supprimées.*

### MCU principal

![Gros plan du microcontrôleur GD32F305VCT6](../assets/images/mcu-gd32f305.jpg)

*Référence **GD32F305VCT6 confirmée par le propriétaire**.*

### Pads de test

![Gros plan des pads de test SWD et UART](../assets/images/test-pads.jpg)

*Les noms des pads doivent être confirmés par continuité.*

### Composants passifs

![Gros plan de composants passifs de la carte](../assets/images/passive-components.jpg)

*Aucune fonction n’est déduite des seuls repères sérigraphiés.*

## Observations à confronter aux mesures

**[Photo]** Des marquages apparentés à **SWDIO, SWCLK, RST, TX, RX, GND et 3V3/3.3V** sont visibles. **[À confirmer]** Un pad sérigraphié `TX` ou `RX` peut appartenir au GD32, au WBR3 ou à l’afficheur. Le connecteur blanc existant n’est donc pas présumé être le port UART du MCU.

La photo de composants passifs fait notamment apparaître les repères `FB6`, `DR5`, `DR6`, `DR18`, `DR1`, `R22`, `R118`, `R119`, `R60`, `R61`, `R39`, `R69`, `C58`, `C59`, `C6`, `C62` et `C63` selon la lecture visuelle. Ces repères sont des indices de travail, pas une nomenclature validée.

## Cartographie hors tension

Avec la carte débranchée et un multimètre en mode continuité :

1. Identifier chaque pad et photographier sa position.
2. Vérifier la continuité vers la broche correspondante du MCU.
3. Déterminer si le connecteur blanc est relié au GD32, au WBR3 ou à l’afficheur.
4. Repérer `BOOT0` (pin 94) et `BOOT1/PB2` (pin 37), ainsi que leurs résistances ou jumpers.
5. Relever ensuite les tensions en fonctionnement normal, sans injecter de tension externe.

| Point | Cible attendue pour le GD32F305VCT6 | Statut |
|---|---|---|
| `TX` | PA9, pin 68, ou autre périphérique | **[À confirmer]** |
| `RX` | PA10, pin 69, ou autre périphérique | **[À confirmer]** |
| `SWDIO` | PA13, pin 72 | **[À confirmer]** |
| `SWCLK` | PA14, pin 76 | **[À confirmer]** |
| `RST` | NRST, pin 14 | **[À confirmer]** |
| `GND` | Masse, par exemple VSS_2 pin 74 | **[À confirmer]** |
| `3V3` | Rail logique et tension réelle | **[À confirmer]** |
| `BOOT0` | Pin 94 et niveau au repos | **[À confirmer]** |
| `BOOT1` | PB2 pin 37 et niveau au repos | **[À confirmer]** |

[Ajouter les résultats dans le journal](mesures.md) · [Voir le brochage GD32F305](gd32f305.md)
