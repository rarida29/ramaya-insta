# Ramaya Voyages — consignes pour Claude

Appliquer strictement la règle de nommage ci-dessous et tenir PUBLICATIONS.md à jour.

Visuels publiés sur @ramaya_voyages (Instagram) et partagés sur WhatsApp. Un dossier par publication.
Le registre de toutes les publications est dans [PUBLICATIONS.md](PUBLICATIONS.md).

## Règle de nommage (obligatoire pour toute nouvelle publication)

Chaque fichier doit se comprendre seul, même téléchargé sans son dossier.

```
AAAA-MM-JJ_format_sujet_NN.ext
```

- **AAAA-MM-JJ** : date de publication prévue.
- **format** : `carrousel`, `reel`, `story`, `post` ou `whatsapp`.
- **sujet** : destination puis angle, en minuscules, sans accents, mots séparés par des tirets (`omra-mars`, `maroc-sans-decider`).
- **NN** : ordre des images d'un carrousel ou d'une story, sur 2 chiffres (`01`, `02`…). Pas de numéro pour un fichier unique.

Le dossier porte le même nom sans le numéro. Fichiers annexes : `<nom>_legende.txt` (légende à coller) et `<nom>_couverture.jpg` (couverture d'un Reel).

Exemple :

```
2026-12-22_carrousel_omra-mars/
    2026-12-22_carrousel_omra-mars_01.jpg … _06.jpg
    2026-12-22_carrousel_omra-mars_legende.txt
```

À chaque publication ajoutée, programmée ou mise en ligne, mettre à jour PUBLICATIONS.md.

## Publication automatique

`scripts/publier_carrousel.sh <dossier>` publie un carrousel (images servies depuis la branche `claude/keen-lamport-6kgwvl`). Ajouter `--test` pour vérifier sans publier.
