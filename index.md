---
layout: default
title: "Pawbby MG-CLB001-EU"
description: "Une base documentaire communautaire pour comprendre la litière, documenter son électronique et partager des mesures reproductibles."
permalink: /
eyebrow: "Documentation communautaire"
---

<section class="hero">
  <div>
    <span class="badge">MCU confirmé : GD32F305VCT6</span>
    <h2>Comprendre, réparer, documenter.</h2>
    <p>Un dossier technique collaboratif sur la Pawbby MG-CLB001-EU : mécanique, carte électronique, radio Tuya et récupération du firmware en lecture seule.</p>
  </div>
  <div class="hero-panel">
    <strong>État des connaissances</strong>
    <ul>
      <li>Modèle EU identifié</li>
      <li>MCU confirmé par le propriétaire</li>
      <li>Module radio WBR3 documenté</li>
      <li>Broches à valider par continuité</li>
    </ul>
  </div>
</section>

[Explorer la carte](docs/carte-electronique.md) · [Ajouter une mesure](docs/mesures.md)

<div class="notice notice-warning">
  <strong>Avant toute manipulation</strong>
  <p>Débrancher l’alimentation 12 V, utiliser uniquement de la logique 3,3 V et ne jamais accepter une invite <code>unlock</code>, <code>unsecure</code> ou <code>erase</code>. La levée de protection d’un GD32 peut effacer toute la flash.</p>
</div>

## Par où commencer ?

- **[Vue d’ensemble](docs/vue-ensemble.md)** — identification du modèle, différence EU/US, architecture et niveau de preuve de chaque information.
- **[Fonctionnement](docs/fonctionnement.md)** — cycle de nettoyage, capteurs, pesée, compartiment à déchets et codes d’erreur.
- **[GD32F305VCT6](docs/gd32f305.md)** — broches LQFP100, mémoire flash, modes de boot et recommandations SWD.
- **[Tuya WBR3](docs/wbr3.md)** — Wi-Fi, Bluetooth, alimentation 3,3 V, brochage du module et limites des schémas de référence.
- **[Lecture UART](docs/uart.md)** — procédure conditionnelle avec adaptateur USB-UART 3,3 V et bootloader GigaDevice.
- **[Lecture J-Link/SWD](docs/jlink.md)** — câblage 20 broches, identification de la sonde IAR et commande `savebin`.

## Un savoir partagé, pas une boîte noire

Ce dépôt est conçu pour être enrichi par des mesures : continuité des pads, tensions, référence exacte des composants, sorties J-Link Commander et empreintes des dumps. Chaque information porte un statut pour distinguer **fait vérifié**, **confirmation utilisateur**, **observation photo** et **hypothèse**.

<div class="notice">
  <strong>Pas de schéma complet public</strong>
  <p>Les schémas Pawbby déposés à la FCC sont confidentiels. Les circuits Tuya cités dans les sources sont des références d’intégration du WBR3, pas le schéma électrique de cette carte.</p>
</div>

[Consulter les sources](docs/sources.md) · [Lire le guide de contribution](https://github.com/Jero6-sw/pawbby-mg-clb001-eu/blob/main/CONTRIBUTING.md)
