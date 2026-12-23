---
layout: default
title: "Vue d’ensemble"
description: "Identification de la Pawbby MG-CLB001-EU, variantes documentaires et architecture électronique supposée."
permalink: /docs/vue-ensemble/
eyebrow: "Comprendre le produit"
---

## Identification

| Élément | Information | Statut |
|---|---|---|
| Produit | PAWBBY Smart Self-nettoyant Cat Litter Box | **[Vérifié]** déclaration UE |
| Modèle | **MG-CLB001-EU** | **[Vérifié]** déclaration UE |
| Fabricant | Beijing Kitten&Puppy Technology Co., Ltd. | **[Vérifié]** déclaration UE |
| Version logicielle | **1.2.0** | **[Vérifié]** déclaration UE |
| Adaptateur | **YJS018Z37-1201500G** | **[Vérifié]** déclaration UE |
| Alimentation | **12 V, 1,5 A, 18 W** | **[Vérifié]** documentation / revue EU |
| Directives | 2014/53/UE, 2011/65/UE, 2009/125/CE | **[Vérifié]** déclaration UE |
| Déclaration signée | Pékin, **5 janvier 2024** | **[Vérifié]** déclaration UE |
| Poids EU | **13,5 kg** | **[Revue EU]** |
| Compartiment à déchets | **8,6 L** | **[Revue EU]** |
| Dimensions EU | **496 × 500 × 460 mm** | **[Revue EU]** |
| Cordon EU | **1,5 m** | **[Revue EU]** |
| Wi-Fi | **2,4 GHz uniquement** | **[Revue EU]** |

## Ne pas mélanger les variantes

Le manuel officiel public trouvé concerne le **MG-CLB001-US**. La déclaration et le test iXBT décrivent le **MG-CLB001-EU**. Les valeurs US restent utiles pour comprendre la mécanique, mais ne sont pas automatiquement applicables à la version EU.

| Caractéristique | Manuel US | Revue EU |
|---|---:|---:|
| Poids | 13,6 kg | 13,5 kg |
| Dimensions | 496 × 500 × 640 mm | 496 × 500 × 460 mm |
| Cordon | 1,8 m | 1,5 m |
| Compartiment à déchets | 8,6 L | 8,6 L |
| Alimentation | 12 V, 1,5 A, 18 W | 12 V, 1,5 A, 18 W |

Le manuel US indique aussi une plage de **4 à 40 °C**, une humidité de **30–70 % HR** et une entrée adaptateur **100–240 V AC, 50/60 Hz**.

## Architecture électronique

**[Hypothèse]** La carte semble répartir les fonctions entre :

- un **MCU principal GigaDevice GD32F305VCT6** pour l’application, le moteur, les capteurs et l’afficheur ;
- un **module Tuya WBR3** pour le Wi-Fi et le Bluetooth ;
- une liaison UART entre les deux, plausible mais **non prouvée**.

**[Confirmation utilisateur]** Le propriétaire a confirmé le **23 décembre 2026** que le MCU est bien un **GD32F305VCT6**. Cette confirmation lève l’ambiguïté de lecture du marquage pour ce dossier, mais ne remplace pas les tests de continuité avant câblage.

**[Vérifié]** L’entrée externe est en 12 V et le WBR3 fonctionne en 3,0–3,6 V.

**[À confirmer]** Les régulateurs, drivers moteur, diviseurs de mesure, capteurs et rails intermédiaires ne sont pas encore cartographiés.

## Niveaux de preuve utilisés

- **[Vérifié]** : source officielle, rapport FCC ou documentation technique identifiée.
- **[Revue EU]** : test iXBT portant sur le modèle européen.
- **[Confirmation utilisateur]** : information confirmée par le propriétaire.
- **[Photo]** : observation visuelle, parfois ambiguë.
- **[Hypothèse]** : explication plausible non démontrée.
- **[À confirmer]** : mesure ou continuité nécessaire.

## Pages liées

- [Fonctionnement mécanique]({{ '/docs/fonctionnement/' | relative_url }})
- [Carte électronique et photos]({{ '/docs/carte-electronique/' | relative_url }})
- [Fiche GD32F305]({{ '/docs/gd32f305/' | relative_url }})
- [Fiche WBR3]({{ '/docs/wbr3/' | relative_url }})
