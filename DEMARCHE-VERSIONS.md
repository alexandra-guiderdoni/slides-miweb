# Démarche de publication des variantes

Cette procédure est le chemin court pour publier une nouvelle variante `miweb-objectifs-2030-vN` ou une variante thématique nommée. Elle complète le README racine et renvoie au guide long quand il faut détailler les contrôles, l’inspection locale ou la publication GitHub Pages.

Par défaut, seules les images de slides, les alternatives textuelles et les sources de la variante changent. La génération du dossier de jeu et la publication sur l’accueil racine restent deux actions techniques séparées.

Une livraison finale avec commit ou push d’une nouvelle variante inclut toutefois automatiquement sa publication sur l’accueil racine avec `publish_variant.py`, sauf demande explicite de conserver un brouillon non publié. L’utilisateur n’a pas à demander séparément l’ajout au catalogue.

Les variantes déjà publiées `miweb-objectifs-2030-v1` à `miweb-objectifs-2030-v4` sont des références stables : ne pas les modifier pour publier une nouvelle variante.

## Positionnement documentaire

- `README.md` : entrée courte et commandes principales.
- `DEMARCHE-VERSIONS.md` : procédure opérationnelle de publication.
- `GUIDE-REGENERATION-SITES-SLIDES.md` : mode opératoire complet pour les cas longs, l’inspection locale et les preuves.
- `matrice-slide-ai/README.md` : fonctionnement de la matrice.
- `docs/prd/`, `docs/prompts/`, `docs/goals/` : cadrages et objectifs historiques, conservés hors racine.

## Sources

- Images validées : dossier `outputs/ia-slides/...` du projet actif.
- Dépôt local de publication : `/Users/alex/Claude/projets-heberges/slides-miweb`.
- Dépôt GitHub : <https://github.com/alexandra-guiderdoni/slides-miweb>.
- Site public : <https://alexandra-guiderdoni.github.io/slides-miweb/>.
- Source éditoriale : note validée utilisée pour produire le storyboard de la variante.

## Chemin heureux

```bash
python3 matrice-slide-ai/create_variant.py \
  --slug <dossier-variante> \
  --title "Titre public" \
  --storyboard chemin/storyboard.md \
  --slides-dir chemin/assets/slides
python3 <dossier-variante>/build.py
scripts/validate_variant.sh <dossier-variante>
python3 matrice-slide-ai/publish_variant.py --slug <dossier-variante>
scripts/validate_variant.sh <dossier-variante>
git status --short
git diff -- README.md DEMARCHE-VERSIONS.md GUIDE-REGENERATION-SITES-SLIDES.md index.html published-versions.json <dossier-variante>
scripts/push-pages.sh
```

Si les images source sont préfixées, ajouter `--slide-prefix <prefixe>` à la commande de création. Si le jeu devient un support public durable, mettre à jour le README racine avant le diff et le push.

## Étapes

Dans slides.json, renseigner la transcription descriptive et le discours oral, deux champs obligatoires et distincts. Vérifier le rendu des notes, de leurs liens HTTPS et du gras dans la présentation et les deux exports d’alternatives. Tester aussi le retour et l’avance navigateur quand l’URL précédente ou suivante demande ?slides=all.

1. Préparer les images validées `slide-01.png` à `slide-NN.png`, ou noter leur préfixe si elles sont nommées autrement, et le storyboard source.
2. Créer le dossier de variante avec `matrice-slide-ai/create_variant.py`.
3. Vérifier que les images et le storyboard ont bien été copiés dans le dossier généré.
4. Mettre à jour `slides.json` : titre, alternative courte, description, textes visibles et message.
5. Refaire une passe avec le skill `alt-text` sur les alternatives courtes de `slides.json` : chaque `alt` doit remplacer l’information utile, rester court, éviter les formules comme « image de » et ne pas inventer d’information absente du visuel ou du contexte.
6. Lancer `python3 <dossier-variante>/build.py` pour générer seulement le dossier de variante.
7. Vérifier :
   - `scripts/validate_variant.sh <dossier-variante>`.
8. Inspecter localement au navigateur :
   - `<dossier-variante>/#slide-01` ;
   - `<dossier-variante>/?projection=1#slide-01` ;
   - `<dossier-variante>/alternatives.html`.
9. Vérifier que la navigation par swipe horizontal est conservée dans le diaporama, dans les pages générées et dans les tests de contrat.
10. Publier explicitement avec `python3 matrice-slide-ai/publish_variant.py --slug <dossier-variante>`.
11. Vérifier que `published-versions.json` et `index.html` racine ont changé uniquement après cette publication.
12. Mettre à jour le README racine si le nouveau jeu doit être documenté comme support public.
13. Pousser sur GitHub Pages avec `scripts/push-pages.sh`.

## Création avec la matrice

La matrice est le chemin recommandé pour tout nouveau jeu :

```bash
python3 matrice-slide-ai/create_variant.py \
  --slug <dossier-variante> \
  --title "Titre public" \
  --storyboard chemin/storyboard.md \
  --slides-dir chemin/assets/slides
```

Cette commande crée un dossier autonome et ne publie jamais. Elle ne change ni `index.html` racine ni `published-versions.json`.

Si le lot source utilise des noms préfixés, par exemple `checklist-span-slide-01.png`, ajouter :

```bash
--slide-prefix checklist-span-
```

La matrice copie alors les images en `assets/slides/slide-*.png`.

Optimiser les images avec `scripts/optimiser-images.sh <dossier-variante>` avant le build. Si des PNG sont optimisés ou remplacés après génération, relancer `python3 <dossier-variante>/build.py` pour reconstruire le ZIP.

Si le ZIP dépasse la limite GitHub de 100 Mio, le jeu peut générer plusieurs archives sans modifier les images. Conserver `<slug>-slides.zip` pour la première partie et déclarer les fichiers, leurs libellés et les bornes entières inclusives `first` et `last` dans `download_parts` de `variant.json` : l’accueil les reprend lors de `publish_variant.py`. La matrice actuelle produit ces parties et valide la partition avant écriture ; ne pas supposer ce comportement dans un ancien générateur. Les tests du jeu doivent vérifier la couverture complète, sans doublon, la fidélité des images et une taille inférieure à 100 Mio par archive. `ecommerce-opquast-v5/` applique ce découpage aux slides 1 à 66 et 67 à 132.

Les validateurs HTML utilisent les dépendances npm verrouillées à la racine. Si elles manquent, lancer `npm ci`, puis relancer `scripts/validate_variant.sh`.

## Publication séparée

Publier seulement après génération et vérifications :

```bash
python3 matrice-slide-ai/publish_variant.py --slug <dossier-variante>
scripts/validate_variant.sh <dossier-variante>
```

`publish_variant.py` est la seule commande autorisée à modifier `published-versions.json` et `index.html` racine. Elle refuse un jeu dont les pages générées, les archives déclarées ou les tests sont absents ou en échec. Pour les parties déclarées, elle compare aussi les fichiers embarqués aux images et aux alternatives courantes.

Le libellé de la tuile vient de `catalog_label` dans `variant.json` quand ce champ est renseigné ; sinon il reprend `site_title`. Utiliser `catalog_label` quand l’accueil doit préciser une partie, un commanditaire ou une collection sans renommer le titre interne du jeu.

Elle date aussi le jeu dans le catalogue : `date_publication` au premier passage, puis `date_maj` aux suivants. Ces deux champs alimentent les tuiles de l’accueil et ne s’éditent pas à la main. Détail dans `matrice-slide-ai/README.md`.

Après publication racine, inspecter le diff avant tout push :

```bash
git status --short
git diff -- README.md DEMARCHE-VERSIONS.md GUIDE-REGENERATION-SITES-SLIDES.md index.html published-versions.json <dossier-variante>
```

## Variantes thématiques nommées

Utiliser un dossier thématique nommé quand le jeu de slides ne remplace pas les variantes `Objectifs 2030` V1 à V4, mais ajoute un nouveau support dans le même modèle GitHub Pages.

Pour une variante thématique :

- garder le modèle de publication existant : `index.html`, `alternatives.html`, `accessibilite.html`, `alternatives.md`, `assets/slides/`, `assets/downloads/`, `source/` et `slides.json` ;
- conserver les images validées dans `assets/slides/` ;
- renseigner `slides.json` comme source canonique des transcriptions : `alt`, `description`, `textes_visibles`, `message` et `donnees_a_transcrire` ;
- vérifier les deux accordéons (description détaillée et discours oral), les textes visibles dans la description de la matrice actuelle et les transcriptions dans `alternatives.html` et `alternatives.md` ;
- lister la variante dans l’accueil racine seulement avec `publish_variant.py`, après génération et vérification ;
- ne pas renommer, déplacer ni modifier `miweb-objectifs-2030-v1`, `miweb-objectifs-2030-v2`, `miweb-objectifs-2030-v3` ou `miweb-objectifs-2030-v4`.

## Variantes publiées

- V1 : variante initiale de 10 slides.
- V2 : variante de 10 slides centrée sur la chaîne qualité durable.
- V3 : variante de 8 slides centrée sur la dette visible, les portes qualité, le run, la mutualisation et les arbitrages.
- V4 : variante de 8 slides centrée sur la chaîne de preuve de l’accès réel, avec cadrage, contrôles croisés, run, mutualisation, arbitrages et indicateurs consolidables.
- Jeu 5 : support thématique « Offre mutualisée de listes de diffusion », version condensée.
- Jeu 6 : support thématique « Offre mutualisée de listes de diffusion », version longue.
- Jeu 7 : support thématique « SPAN / PAN - accessibilité numérique ».
- Jeu 8 : support thématique « Mise en gouvernance du SPAN ».
- Jeu 9 : support thématique « Checklist SPAN opérationnel ».
- Jeu 10 : support thématique « Émojis accessibles - réseaux sociaux ».

Cette liste historique ne décrit pas tout le catalogue actuel. Consulter `published-versions.json` et le README racine pour les jeux suivants ; le dernier jeu est `ecommerce-opquast-v5/`.

## Reprendre une correction après audit

L’état courant du jeu e-commerce, la clôture de l’issue #15 et les réserves conservées sont centralisés dans le [README](README.md#état-et-reprise-du-chantier-e-commerce). La reprise autorisée et la réception indépendante sur écran sont terminées ; la vidéoprojection reste non testée.

Pour une future correction, fixer le périmètre autorisé avant toute modification. Si les PNG sont gelés, conserver les textes visibles et la transcription conformes au visuel. Quand les images sont reprises, synchroniser sources, transcriptions, notes, exports et archives, puis faire une réception indépendante des visuels modifiés. Distinguer les essais réellement effectués des limites conservées lors d’une clôture.

## Comportement tactile commun

Les variantes 1 à 4 et les jeux 5 à 10 partagent une navigation par swipe horizontal dans le diaporama. Toute future variante ou tout futur jeu de slides doit conserver ce comportement dans son `build.py`, ses pages générées et ses tests de contrat :

- swipe vers la gauche : slide suivante ;
- swipe vers la droite : slide précédente ;
- seuil minimal : 48 pixels horizontaux ;
- protection du scroll vertical : le geste horizontal doit dominer le mouvement vertical ;
- exclusion des cibles interactives : liens, boutons, champs, accordéons et contrôles DSFR.

Validation réalisée avant publication des jeux 5 et 6 : test iPhone hors réseau local via serveur local `127.0.0.1:8010` exposé temporairement avec `localtunnel`, puis contrôle des deux jeux sur `#slide-06`.

## Points de vigilance

- Ne pas modifier une version déjà publiée pour créer une variante.
- Ne pas publier une image sans alternative textuelle correspondante.
- Ne pas publier un site GitHub Pages qui expose les images sans leurs transcriptions.
- Ne pas inventer de chiffre, de seuil ou d’engagement absent de la note source.
- Ne pas présenter la variante comme auditée RGAA sans audit dédié.
- Garder l’accueil racine cohérent avec la dernière version publiée.
- Ne pas pousser avant d’avoir vérifié le diff et l’URL publique attendue après publication.
