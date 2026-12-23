# Contribuer à la documentation Pawbby

Merci de contribuer à ce dossier communautaire. Les mesures reproductibles et les sources primaires sont préférables aux suppositions.

## Proposer une modification

1. Créer une branche à partir de `main`.
2. Modifier les fichiers Markdown dans `docs/`, ou le README.
3. Ajouter les sources et préciser le modèle concerné (`MG-CLB001-EU` ou `MG-CLB001-US`).
4. Lancer `python3 scripts/validate_docs.py`.
5. Ouvrir une pull request en décrivant les changements et les vérifications effectuées.

Dans les Markdown, utiliser des liens relatifs standard : `docs/page.md` depuis la racine, `page.md` entre pages de `docs/`, et `../assets/images/image.jpg` pour les images. Ne pas utiliser de balises Liquid dans les Markdown ; le plugin Jekyll convertit les liens de pages lors de la génération du site.

## Étiquettes de preuve

Utiliser explicitement l’un de ces statuts :

- **[Vérifié]** : document officiel, rapport FCC ou source technique identifiée ;
- **[Revue EU]** : information issue du test iXBT du modèle européen ;
- **[Confirmation utilisateur]** : information confirmée par le propriétaire, mais pas nécessairement recoupée par une mesure publique ;
- **[Photo]** : observation visuelle, avec réserve si le marquage est ambigu ;
- **[Hypothèse]** : explication plausible non démontrée ;
- **[À confirmer]** : mesure ou test de continuité nécessaire.

Ne pas transformer une hypothèse en fait dans les titres, les tableaux ou les procédures.

## Sécurité et confidentialité

- Ne pas publier de procédure destructive sans avertissement explicite et sans sauvegarde préalable.
- Ne jamais recommander `unlock`, `unsecure`, `erase` ou une modification des option bytes comme étape de lecture.
- Ne pas ajouter au dépôt de secrets, de jetons, de coordonnées personnelles ou de métadonnées GPS.
- Vérifier les métadonnées des images avant publication. Les photos du dépôt ne contiennent que leur orientation EXIF minimale.
- Distinguer les schémas de référence Tuya du câblage réel de la Pawbby.

## Validation

La validation utilise uniquement la bibliothèque standard Python :

```sh
python3 scripts/validate_docs.py
```

Elle contrôle les fichiers requis, les liens Markdown locaux, les permaliens et la présence de métadonnées GPS dans les JPEG.
