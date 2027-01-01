# Mode opératoire - créer et publier un jeu de slides

Ce document détaille la procédure propre à `matrice-slide-ai/`. En cas de tension avec les documents racine, suivre d’abord `AGENTS.md`, puis le README racine, `DEMARCHE-VERSIONS.md` et `GUIDE-REGENERATION-SITES-SLIDES.md`.

## Préparer

Réunir :

- un dossier contenant les images `slide-*.png`, ou des images préfixées comme `checklist-span-slide-01.png` ;
- un storyboard source ;
- le titre public du jeu ;
- si nécessaire, un libellé distinct pour la tuile d’accueil ;
- le slug public du dossier, en minuscules et sans espace.

## Créer le jeu autonome

```bash
python3 matrice-slide-ai/create_variant.py \
  --slug nouveau-jeu \
  --title "Titre public" \
  --storyboard chemin/storyboard.md \
  --slides-dir chemin/assets/slides
```

La commande doit créer un nouveau dossier. Elle refuse d’écraser un dossier existant et ne change ni `index.html` racine ni `published-versions.json`.

Si le lot source utilise un préfixe, le déclarer au lieu de renommer manuellement :

```bash
python3 matrice-slide-ai/create_variant.py \
  --slug nouveau-jeu \
  --title "Titre public" \
  --storyboard chemin/storyboard.md \
  --slides-dir chemin/assets/slides \
  --slide-prefix checklist-span-
```

La matrice copie alors `checklist-span-slide-01.png` vers `assets/slides/slide-01.png`.

## Compléter les transcriptions

Les champs `description`, `transcription` et `notes_orateur` sont obligatoires et distincts. Les deux accordéons de la présentation contiennent la description détaillée (avec le message à retenir et les textes visibles) et le discours oral. La transcription reste dans `alternatives.html` et `alternatives.md`. Pour créer un lien source, utiliser [documentation officielle](https://exemple.fr/source) ; les URL HTTPS en clair sont aussi rendues cliquables en HTML. Le balisage **gras** devient une emphase sémantique.

Ouvrir `nouveau-jeu/slides.json` et vérifier chaque entrée :

- `numero` ;
- `titre` ;
- `image` ;
- `alt` ;
- `description` ;
- `textes_visibles` ;
- `message` ;
- `donnees_a_transcrire` ;
- `transcription` ;
- `notes_orateur`.

Ne pas recopier le message à retenir dans `transcription` : le générateur le publie séparément et refuse le doublon.

Relire ensuite chaque slide à l’écran et confirmer que `donnees_a_transcrire` contient toutes ses informations indispensables : chiffres, seuils, noms, décisions. Le build vérifie leur présence dans la transcription, pas l’oubli d’une donnée dans la liste. Consigner cette relecture (date, relecteur, slides vues) dans `source/` avant de publier.

Si les images ne mesurent pas 1672 x 941 pixels, déclarer leur taille dans `slide_dimensions` de `variant.json`.

Ne pas publier d’image sans alternative textuelle et description.

## Générer

Optimiser les images avec `scripts/optimiser-images.sh nouveau-jeu` avant cette étape. Si les images sont remplacées ou optimisées après génération, relancer `python3 nouveau-jeu/build.py` pour reconstruire le ZIP.

```bash
python3 nouveau-jeu/build.py
```

Sorties attendues :

- `nouveau-jeu/index.html` ;
- `nouveau-jeu/alternatives.html` ;
- `nouveau-jeu/accessibilite.html` ;
- `nouveau-jeu/alternatives.md` ;
- `nouveau-jeu/assets/downloads/nouveau-jeu-slides.zip`.

Le ZIP peut être découpé en parties via `download_parts` dans `variant.json` : voir [le guide racine](../GUIDE-REGENERATION-SITES-SLIDES.md#archives-en-plusieurs-parties). Vérifier toutes les parties, pas seulement le premier fichier.

## Vérifier

Tester le retour et l’avance navigateur depuis une URL ?slides=all : toutes les slides doivent réapparaître lorsque l’historique revient à ce mode. Tester aussi les liens d’évitement au clavier depuis une slide intermédiaire, puis le retour depuis le mode toutes les slides vers cette ancre. Contrôler les textes de question dans la description, les panneaux visibles sans JavaScript, les liens des notes orales, l’absence de nonce fixe et les empreintes CSP SHA-256.

```bash
scripts/validate_variant.sh nouveau-jeu
```

Ce script lance les tests du jeu, `html-validate` et `vnu-jar` depuis les dépendances npm verrouillées à la racine. Si elles ne sont pas installées, lancer `npm ci` depuis la racine du dépôt.

Inspecter aussi localement :

```bash
scripts/serve-local.sh 8000
```

Pages à ouvrir :

```text
http://127.0.0.1:8000/nouveau-jeu/
http://127.0.0.1:8000/nouveau-jeu/?projection=1#slide-01
http://127.0.0.1:8000/nouveau-jeu/?slides=all#diaporama
http://127.0.0.1:8000/nouveau-jeu/alternatives.html
```

## Publier sur l’accueil

Après validation :

```bash
python3 matrice-slide-ai/publish_variant.py --slug nouveau-jeu
scripts/validate_variant.sh nouveau-jeu
```

Cette commande est la seule étape qui change `published-versions.json` et `index.html` racine. Elle vérifie les pages générées, le ZIP et les tests du jeu avant d’écrire.

Avant de publier, renseigner `catalog_label` dans `nouveau-jeu/variant.json` seulement si la tuile doit différer de `site_title`. Ne pas modifier directement le libellé dans `published-versions.json`, car une republication le recalculerait depuis les métadonnées du jeu.

Elle inscrit également la date du jour comme `date_publication` du nouveau jeu, date que l’accueil affiche sur sa tuile. Republier plus tard ajoutera `date_maj` sans toucher à la première. Ne pas renseigner ces champs à la main.

## Contrôler avant commit

```bash
git status --short
git diff --stat
git diff -- README.md DEMARCHE-VERSIONS.md GUIDE-REGENERATION-SITES-SLIDES.md index.html published-versions.json nouveau-jeu
```

Ne pas ajouter les caches, `.DS_Store`, captures temporaires ou sorties locales non liées au jeu publié.

Pour pousser sans blocage silencieux sur une invite Git, utiliser :

```bash
scripts/push-pages.sh
```
