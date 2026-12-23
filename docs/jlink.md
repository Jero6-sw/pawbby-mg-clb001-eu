---
layout: default
title: "Lecture du firmware par J-Link/SWD"
description: "Procédure de lecture SWD avec une sonde J-Link, incluant l’identification prudente d’une ancienne sonde IAR."
permalink: /docs/jlink/
eyebrow: "Récupération · Procédure conditionnelle"
---

<div class="notice notice-danger">
  <strong>Ne pas débloquer la puce</strong>
  <p>Si J-Link Commander propose <code>unlock</code> ou <code>unsecure</code>, <strong>annuler immédiatement</strong>. Sur les GD32, cette opération peut provoquer un effacement massif. Ne pas exécuter <code>erase</code> et ne pas modifier les option bytes.</p>
</div>

## Sondes disponibles

- **MPLAB SNAP : non recommandé** pour ce GD32. La documentation Microchip le destine aux familles **PIC, dsPIC, AVR et SAM** ; la présence physique de signaux SWD ne suffit pas à en faire un programmateur GD32 avec MPLAB X/IPE.
- **Ancienne sonde JLINK-ARM-IAR de IAR Systems, datant de décembre 2015 :** potentiellement utilisable si son modèle OEM et ses licences le permettent. Son identité doit être établie avant tout usage ou mise à jour.

## Identifier la sonde avant de la connecter à la carte

Connecter la sonde **seule au PC**, sans la Pawbby, puis ouvrir J-Link Commander et relever :

- `Firmware` ;
- `Hardware` ;
- `S/N` ;
- `License(s)` ;
- `VTref`.

Ne pas accepter une mise à jour du firmware de la sonde tant que sa référence OEM exacte n’est pas connue. Conserver la sortie dans [le journal]({{ '/docs/mesures/' | relative_url }}), en masquant le numéro de série si nécessaire.

## Câblage SWD conditionnel — J-Link 20 broches

| Broche J-Link | Signal | Cible GD32F305VCT6 |
|---:|---|---|
| 1 | VTref | VDD_2, pin **75** — référence de tension, pas alimentation |
| 7 | SWDIO | PA13, pin **72** |
| 9 | SWCLK | PA14, pin **76** |
| 15 | nRESET | NRST, pin **14** |
| 4, 6, 8, 10, 12 | GND | GND de la carte, par exemple VSS_2 pin **74** |
| 19 | 5V-Supply | **Ne pas utiliser** ; alimenter la cible séparément |

Utiliser des fils courts, idéalement **moins de 15 cm**, et une masse commune fiable. Débrancher la carte avant le câblage ; elle peut ensuite être alimentée par son alimentation normale.

## Commandes J-Link Commander

Après validation du device et du câblage :

```text
si SWD
speed 100
device GD32F305VCT6
connect
```

SEGGER indique que le **GD32F305VCT6** est supporté par plusieurs modèles J-Link en SWD/JTAG, mais cela ne garantit pas la compatibilité de cette ancienne sonde OEM précise.

Si la connexion réussit :

```text
h
mem8 0x08000000 16
savebin pawbby-gd32f305.bin 0x08000000 0x40000
```

- `h` arrête le cœur ;
- `mem8` contrôle les premiers octets lus ;
- `savebin` utilise la syntaxe documentée `SaveBin filename addr NumBytes`.

Vérifier que le fichier fait **262 144 octets**, qu’il n’est pas uniforme à `00` ou `FF`, puis calculer son empreinte :

```sh
sha256sum pawbby-gd32f305.bin
```

## En cas de doute

Arrêter la procédure si le device est mal identifié, si la sonde demande une mise à jour inconnue ou si une invite de déblocage apparaît. Consigner le message exact plutôt que d’essayer une opération destructive.

[Voir le brochage GD32F305]({{ '/docs/gd32f305/' | relative_url }}) · [Sources SEGGER]({{ '/docs/sources/' | relative_url }})
