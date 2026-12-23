---
layout: default
title: "Fonctionnement mécanique"
description: "Cycle de nettoyage, capteurs, pesée, vue éclatée et codes d’erreur documentés."
permalink: /docs/fonctionnement/
eyebrow: "Comprendre le produit"
---

## Cycle de nettoyage

D’après le manuel et la revue du modèle EU :

1. La litière mesure le poids du chat.
2. Des capteurs infrarouges détectent l’approche et la présence ; le nettoyage est interrompu ou inhibé pendant la présence du chat.
3. Après le départ du chat, le tambour est entraîné par une roue ou un engrenage et tourne pour tamiser la litière agglomérante.
4. Les déchets tombent dans le compartiment inférieur ; la litière propre reste dans le tambour.
5. La revue indique un démarrage automatique environ **une minute** après le départ du chat.

**[Revue EU]** La précision de pesée annoncée avant calibration est d’environ **5 %**. Les chats recommandés ont plus de **6 mois** et pèsent **1,5 à 8 kg**.

## Vue éclatée du manuel

Les repères relevés sont : `Lid`, `Cat litter port`, `Cat litter compartment`, `Display`, `Entrance`, `Deodorizing pod mounting groove`, `Waste compartment`, `Handle`, `Main body` et `Charging port (back of the main body)`.

Repères PDF du manuel US :

- page 6 : vue éclatée annotée ;
- pages 7–9 : installation ;
- pages 21–22 : démontage, nettoyage, remontage et capteurs infrarouges.

## Codes d’erreur

| Code | Signification / action documentée |
|---|---|
| `W00` | Châssis incliné ou tombé. |
| `W01` | Compartiment incapable de tourner ou rotation difficile ; nettoyer rouleau/engrenage moteur, couper l’alimentation environ 3 s, mettre à jour le firmware si nécessaire. |
| `W03` | Surpoids du compartiment ; effectuer une calibration de pesée. |
| `E01`, `E02`, `E04`, `E05`, `E06`, `E09` | Défaillance d’un composant ; contacter le support. |

Support indiqué dans le manuel : **support@pawbby.com**.

## Ce qui reste à mesurer

**[À confirmer]** Le dossier ne documente pas encore le couple moteur, le type exact des capteurs de poids, le câblage des infrarouges, ni la logique de sécurité logicielle. Ces éléments doivent être ajoutés à partir de mesures ou de documents sourcés, sans déduction à partir de la seule apparence des composants.

[Voir la carte électronique]({{ '/docs/carte-electronique/' | relative_url }}) · [Consulter les sources]({{ '/docs/sources/' | relative_url }})
