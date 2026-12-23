---
layout: default
title: "Mesures et journal"
description: "Journal des révisions et modèles pour consigner les continuités, tensions, sondes et dumps."
permalink: /docs/mesures.html
eyebrow: "Contribuer · Traçabilité"
---

## Journal des révisions

| Version | Date | Changement | Preuve / limite |
|---|---|---|---|
| 0.1 | 2026-12-23 | Création du dossier technique à partir des échanges, documents publics et photos. | Informations étiquetées par niveau de preuve. |
| 0.2 | 2026-12-23 | Migration vers un site GitHub/Jekyll et confirmation du MCU par le propriétaire. | **GD32F305VCT6 confirmé par le propriétaire** ; continuités toujours à mesurer. |
| 0.3 | 2026-12-23 | Correction des liens Markdown et des images pour GitHub et Jekyll. | Liens relatifs standard ; aucune balise Liquid dans les Markdown. |

## Mesures prioritaires

- [ ] Photo nette et droite du marquage complet du MCU.
- [ ] Tableau de continuité de chaque pad et du connecteur blanc.
- [ ] Relevé des rails 12 V, 3,3 V et de toute autre tension mesurée.
- [ ] Sortie J-Link Commander de la sonde IAR : firmware, hardware, S/N, licences et VTref.
- [ ] Résultat de la connexion UART ou SWD, sans opération destructive.
- [ ] Taille et SHA-256 de chaque dump.
- [ ] Identification de la liaison MCU ↔ WBR3 et de l’afficheur.
- [ ] Schéma partiel validé par mesures.

## Modèle de relevé de continuité

Copier ce tableau dans une pull request et remplacer les cases par les résultats réels :

| Pad / connecteur | Broche ou net trouvé | Résistance ou continuité | Tension mesurée | Photo | Statut |
|---|---|---|---|---|---|
| TX | À renseigner | À renseigner | À renseigner | À ajouter | **[À confirmer]** |
| RX | À renseigner | À renseigner | À renseigner | À ajouter | **[À confirmer]** |
| SWDIO | À renseigner | À renseigner | À renseigner | À ajouter | **[À confirmer]** |
| SWCLK | À renseigner | À renseigner | À renseigner | À ajouter | **[À confirmer]** |
| RST | À renseigner | À renseigner | À renseigner | À ajouter | **[À confirmer]** |
| BOOT0 | À renseigner | À renseigner | À renseigner | À ajouter | **[À confirmer]** |
| BOOT1 | À renseigner | À renseigner | À renseigner | À ajouter | **[À confirmer]** |

## Modèle de sortie J-Link

```text
Firmware : à renseigner
Hardware : à renseigner
S/N      : à renseigner ou masquer
Licenses : à renseigner
VTref    : à renseigner
```

Ne pas publier de jeton, de clé, d’adresse personnelle ou de métadonnée GPS. Pour les photos, supprimer les EXIF sensibles avant de les ajouter au dépôt.

## Modèle de dump

| Champ | Valeur |
|---|---|
| Méthode | UART ou J-Link/SWD |
| Device | GD32F305VCT6 |
| Adresse | `0x08000000` |
| Taille attendue | `0x40000` = 262 144 octets |
| Taille mesurée | À renseigner |
| SHA-256 | À renseigner |
| Protection / lecture | À renseigner sans tenter de déblocage |
| Emplacement privé de sauvegarde | À renseigner sans publier de lien signé |

## Ajouter une entrée

Ouvrir une [pull request](https://github.com/Jero6-sw/pawbby-mg-clb001-eu/compare) avec les mesures, les messages d’erreur exacts et les sources. Ne jamais inclure une commande `erase`, `unlock` ou `unsecure` comme étape de lecture.
