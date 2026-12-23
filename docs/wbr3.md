---
layout: default
title: "Module radio Tuya WBR3"
description: "Identification FCC, caractéristiques radio, brochage et précautions d’intégration du module WBR3."
permalink: /docs/wbr3/
eyebrow: "Matériel · Connectivité"
---

## Identification

**[Vérifié FCC]** Le module est identifié comme **Tuya WBR3**, **FCC ID 2ANDL-WBR3**, avec une alimentation **DC 3,0–3,6 V**.

Les rapports FCC indiquent :

- Wi-Fi **802.11b/g/n-HT20**, **2412–2462 MHz** ;
- Bluetooth **2402–2480 MHz** ;
- antenne PCB, gain annoncé **2,5 dBi** ;
- un rapport plus ancien décrit du Bluetooth **4.2**.

La documentation Tuya actuelle décrit le WBR3 avec la référence **W701-VA2-CG**, un MCU **KM4** jusqu’à **100 MHz**, **256 Kio de SRAM**, **2 Mio de flash**, une alimentation **3,0–3,6 V**, 9 GPIO, un UART et une sortie de log.

**[Source tierce]** LibreTiny identifie le WBR3 comme un module à **Realtek RTL8720CF / AmebaZ2**. Cette information ne préjuge pas du firmware réellement présent dans la Pawbby.

## Brochage du module

Connecteur **2 × 8 broches**, pas de **2 mm** :

| Pin | Nom / fonction |
|---:|---|
| 1 | NC |
| 2 | A_7 |
| 3 | EN |
| 4 | A_11 |
| 5 | A_2 |
| 6 | A_3 |
| 7 | A_4 |
| 8 | VCC — 3,3 V |
| 9 | GND |
| 10 | A_12 |
| 11 | A_16 / UART_Log_TXD |
| 12 | A_17 |
| 13 | A_18 |
| 14 | A_19 |
| 15 | RXD — GPIOA_13 / UART0_RXD |
| 16 | TXD — GPIOA_14 / UART0_TXD |

## Contraintes d’intégration Tuya

- courant transitoire maximal indiqué : **324 mA** ;
- courant d’alimentation 3,3 V recommandé : **plus de 400 mA** ;
- garder l’antenne à au moins **15 mm** des pièces métalliques.

<div class="notice notice-warning">
  <strong>Schémas de référence, pas schéma Pawbby</strong>
  <p>Les circuits Tuya 3,3 V et 5 V disponibles dans les sources montrent comment intégrer un WBR3 dans un produit générique. Ils ne prouvent ni les connexions ni les niveaux logiques de la carte Pawbby.</p>
</div>

## Repères de flashage du WBR3 — module séparé

Ces repères viennent de LibreTiny et concernent **le module WBR3 lui-même**, pas le MCU principal :

- `PA15 / RX2` vers le TX de l’adaptateur USB-UART ;
- `PA16 / TX2` vers le RX de l’adaptateur ;
- `PA00` à tirer vers 3,3 V pour le mode download ;
- `PA00` se trouvant sous le PCB du WBR3, le flashage peut nécessiter un dessoudage.

**[À confirmer]** Ne pas utiliser ces points pour lire le GD32. Le firmware du WBR3, celui du GD32 et les données de calibration peuvent être stockés séparément.

[Voir les sources WBR3]({{ '/docs/sources/' | relative_url }}) · [Procédure UART du MCU principal]({{ '/docs/uart/' | relative_url }})
