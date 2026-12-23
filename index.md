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
    <div class="actions">
      <a class="button" href="{{ '/docs/carte-electronique/' | relative_url }}">Explorer la carte</a>
      <a class="button secondary" href="{{ '/docs/mesures/' | relative_url }}">Ajouter une mesure</a>
    </div>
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

<div class="notice notice-warning">
  <strong>Avant toute manipulation</strong>
  <p>Débrancher l’alimentation 12 V, utiliser uniquement de la logique 3,3 V et ne jamais accepter une invite <code>unlock</code>, <code>unsecure</code> ou <code>erase</code>. La levée de protection d’un GD32 peut effacer toute la flash.</p>
</div>

## Par où commencer ?

<div class="card-grid">
  <a class="card" href="{{ '/docs/vue-ensemble/' | relative_url }}">
    <span class="card-icon" aria-hidden="true">⌕</span>
    <h3>Vue d’ensemble</h3>
    <p>Identification du modèle, différence EU/US, architecture et niveau de preuve de chaque information.</p>
  </a>
  <a class="card" href="{{ '/docs/fonctionnement/' | relative_url }}">
    <span class="card-icon" aria-hidden="true">↻</span>
    <h3>Fonctionnement</h3>
    <p>Cycle de nettoyage, capteurs, pesée, compartiment à déchets et codes d’erreur.</p>
  </a>
  <a class="card" href="{{ '/docs/gd32f305/' | relative_url }}">
    <span class="card-icon" aria-hidden="true">▣</span>
    <h3>GD32F305VCT6</h3>
    <p>Broches LQFP100, mémoire flash, modes de boot et recommandations SWD.</p>
  </a>
  <a class="card" href="{{ '/docs/wbr3/' | relative_url }}">
    <span class="card-icon" aria-hidden="true">⌁</span>
    <h3>Tuya WBR3</h3>
    <p>Wi-Fi, Bluetooth, alimentation 3,3 V, brochage du module et limites des schémas de référence.</p>
  </a>
  <a class="card" href="{{ '/docs/uart/' | relative_url }}">
    <span class="card-icon" aria-hidden="true">⇄</span>
    <h3>Lecture UART</h3>
    <p>Procédure conditionnelle avec adaptateur USB-UART 3,3 V et bootloader GigaDevice.</p>
  </a>
  <a class="card" href="{{ '/docs/jlink/' | relative_url }}">
    <span class="card-icon" aria-hidden="true">⌘</span>
    <h3>Lecture J-Link/SWD</h3>
    <p>Câblage 20 broches, identification de la sonde IAR et commande <code>savebin</code>.</p>
  </a>
</div>

## Un savoir partagé, pas une boîte noire

Ce dépôt est conçu pour être enrichi par des mesures : continuité des pads, tensions, référence exacte des composants, sorties J-Link Commander et empreintes des dumps. Chaque information porte un statut pour distinguer **fait vérifié**, **confirmation utilisateur**, **observation photo** et **hypothèse**.

<div class="notice">
  <strong>Pas de schéma complet public</strong>
  <p>Les schémas Pawbby déposés à la FCC sont confidentiels. Les circuits Tuya cités dans les sources sont des références d’intégration du WBR3, pas le schéma électrique de cette carte.</p>
</div>

[Consulter les sources]({{ '/docs/sources/' | relative_url }}) · [Lire le guide de contribution]({{ site.repo_url }}/blob/main/CONTRIBUTING.md)
