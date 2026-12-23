# Pawbby MG-CLB001-EU

Documentation communautaire pour **comprendre, réparer et documenter** la litière connectée Pawbby MG-CLB001-EU.

Le projet rassemble les informations vérifiables sur la mécanique, la carte électronique, le microcontrôleur **GD32F305VCT6** (référence confirmée par le propriétaire), le module **Tuya WBR3** et les procédures de lecture du firmware.

## Documentation

- [Vue d’ensemble](docs/vue-ensemble.md)
- [Fonctionnement mécanique](docs/fonctionnement.md)
- [Carte électronique et photos](docs/carte-electronique.md)
- [MCU GD32F305](docs/gd32f305.md)
- [Module radio WBR3](docs/wbr3.md)
- [Procédure UART](docs/uart.md)
- [Procédure J-Link/SWD](docs/jlink.md)
- [Mesures et journal](docs/mesures.md)
- [Sources](docs/sources.md)

Le fichier `index.md`, les layouts et `_config.yml` préparent un site **Jekyll / GitHub Pages** avec navigation latérale et affichage mobile. Après fusion, l’activation de GitHub Pages permettra de consulter le [site de documentation](https://jero6-sw.github.io/pawbby-mg-clb001-eu/).

## Sécurité

> **Les procédures de récupération sont des procédures de lecture, pas d’effacement.** Ne jamais accepter une invite `unlock`, `unsecure` ou `erase` avant une sauvegarde. Sur les GD32, la levée de protection peut effacer toute la flash. Débrancher la carte avant tout câblage et utiliser uniquement de la logique 3,3 V.

Les schémas électroniques complets de la Pawbby ne sont pas publics : les documents FCC correspondants sont confidentiels. Les schémas Tuya présents dans les sources sont des **circuits de référence du module**, pas le schéma de la carte Pawbby.

## Contribuer

Les corrections, mesures et photos sont les bienvenues via une issue ou une pull request. Consultez [CONTRIBUTING.md](CONTRIBUTING.md) pour les conventions de preuve, de sécurité et de validation.

Vérification locale :

```sh
python3 scripts/validate_docs.py
```

## Licence

Le dépôt est distribué sous **GNU GPL v3**, voir [LICENSE](LICENSE).
