---
layout: default
title: "Lecture du firmware par UART"
description: "Procédure de lecture via le bootloader série du GD32F305VCT6, sans effacement ni modification des protections."
permalink: /docs/uart/
eyebrow: "Récupération · Procédure conditionnelle"
---

<div class="notice notice-danger">
  <strong>Lecture seule — ne pas débloquer la puce</strong>
  <p>Ne jamais lancer <code>erase</code>, <code>unlock</code>, <code>unsecure</code> ou modifier les option bytes avant une sauvegarde. Si l’outil affiche une telle invite, <strong>annuler immédiatement</strong> : la levée de protection peut effacer toute la flash.</p>
</div>

## Conditions préalables

- La référence retenue est **GD32F305VCT6**, confirmée par le propriétaire.
- Les pads UART et BOOT doivent être identifiés par continuité ; le connecteur blanc existant ne doit pas être supposé compatible.
- Utiliser un adaptateur USB-UART en **3,3 V**, jamais en 5 V.
- Débrancher l’alimentation 12 V avant tout câblage ou déplacement de fil.

## Matériel

- adaptateur USB-UART **3,3 V** ;
- fils courts et multimètre ;
- alimentation normale de la carte, connectée seulement après le câblage hors tension ;
- [GD32 All-In-One Programmer](https://www.gd32mcu.com/en/download/7).

## Câblage conditionnel

| Adaptateur / jumper | Cible GD32F305VCT6 |
|---|---|
| RX de l’adaptateur | PA9 / USART0_TX, pin **68** |
| TX de l’adaptateur | PA10 / USART0_RX, pin **69** |
| GND | GND commun avec la carte |
| BOOT0 vers 3,3 V | BOOT0, pin **94** — mode System Memory |
| BOOT1 vers GND | BOOT1 / PB2, pin **37** |

Le croisement RX/TX est intentionnel. Pour BOOT0, utiliser le rail 3,3 V uniquement après avoir vérifié qu’il alimente bien le MCU ; ne pas injecter de tension dans un rail inconnu.

## Déroulement

1. **Hors tension**, vérifier le marquage, la continuité des fils et l’absence de 5 V sur l’interface.
2. Relier RX, TX et GND selon le tableau.
3. Configurer **BOOT0 = 1** et **BOOT1 = 0** avec des jumpers ou fils appropriés, sans modifier les option bytes.
4. Mettre la carte sous tension ou effectuer un reset pour démarrer dans le System Memory.
5. Dans GD32 All-In-One Programmer, sélectionner le port COM et le modèle exact, puis cliquer sur **Connect**.
6. Si la connexion réussit et que l’outil propose **Read Flash**, lire :
   - adresse : `0x08000000` ;
   - taille : `0x40000` ;
   - nom d’exemple : `pawbby-gd32f305.bin`.
7. Vérifier que le fichier fait exactement **262 144 octets** et qu’il n’est pas composé uniquement de `00` ou de `FF`.
8. Conserver une copie et calculer son empreinte :

```sh
sha256sum pawbby-gd32f305.bin
```

9. Couper l’alimentation, remettre **BOOT0 et BOOT1 dans leur état d’origine**, débrancher l’adaptateur puis redémarrer normalement.

## En cas d’échec

Ne pas enchaîner les tentatives destructives. Vérifier l’orientation RX/TX, la masse, le niveau 3,3 V, les états BOOT0/BOOT1, le reset et la référence exacte du MCU. Si la connexion échoue, consigner le message exact dans [le journal]({{ '/docs/mesures/' | relative_url }}).

## Limites du dump

- Un dump binaire n’est pas le code source.
- Il peut être chiffré ou contenir des données constructeur.
- Le firmware du WBR3 et les données de calibration peuvent se trouver ailleurs.
- La présence d’un connecteur UART ne prouve pas qu’il est relié au bootloader du GD32.

[Voir le brochage GD32F305]({{ '/docs/gd32f305/' | relative_url }}) · [Essayer la procédure J-Link/SWD]({{ '/docs/jlink/' | relative_url }})
