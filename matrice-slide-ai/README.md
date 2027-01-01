# Matrice slide IA

`matrice-slide-ai/` est la matrice canonique pour créer de nouveaux jeux de slides statiques et autonomes.

Elle n’est pas une variante publiée. Elle sert à copier le modèle de génération, les tests de contrat, le favicon et les exemples de sources dans un nouveau dossier de jeu.

## Positionnement documentaire

- `README.md` explique le rôle de la matrice et ses invariants.
- `MODE-OPERATOIRE.md` donne la procédure complète de création, génération, vérification et publication.
- Les documents racine gardent l’autorité en cas de tension : `AGENTS.md`, puis `README.md`, `DEMARCHE-VERSIONS.md` et `GUIDE-REGENERATION-SITES-SLIDES.md`.
- Les PRD, prompts et goals dans `docs/` sont du contexte historique, pas la procédure active.

## Règles

- Le retour ou l’avance navigateur vers ?slides=all doit restaurer toutes les slides ; la CSP statique s’appuie sur des empreintes SHA-256 et aucun nonce fixe.
- `description`, `transcription` et `notes_orateur` sont obligatoires et distincts des alternatives textuelles. La présentation affiche exactement deux accordéons par slide : description détaillée et discours oral. La description expose aussi le message à retenir et les textes visibles, notamment les énoncés et propositions des questions. La transcription reste disponible dans `alternatives.html` et `alternatives.md`.
- Le champ `message` est publié séparément dans la présentation, `alternatives.html` et `alternatives.md`. Le build refuse une transcription qui l’introduit déjà par un titre ou une ligne « Message à retenir », avec ou sans texte à la suite ; une puce qui reprend ce texte affiché reste permise.
- `donnees_a_transcrire` liste les seules informations indispensables de la slide. Le build vérifie que chacune figure en entier dans la transcription, sans tenir compte de la casse, des suites d’espaces, de la forme Unicode (NFKC), du type d’apostrophe ni du gras. Un nombre est comparé en entier : 10 n’est pas trouvé dans 10 000. Séparer donc une suite de nombres par des virgules ou des puces, car « 100 125 145 » est lu comme un seul nombre. Ce contrôle ne prouve pas que la liste est complète : la relecture éditoriale reste nécessaire.
- Le build compare la taille réelle de chaque PNG à `slide_dimensions` dans `variant.json` (1672 x 941 par défaut) et refuse tout écart.
- Le README généré ignore les fichiers cachés, les caches et les artefacts locaux de `source/`.
- Les liens d’évitement conservent la slide active et l’historique mémorise cette position. Sans JavaScript, les panneaux de description et de discours restent visibles.
- Le rendu HTML des discours accepte les liens HTTPS Markdown ou en clair, le gras Markdown, les listes, les citations et le code en ligne.

- `create_variant.py` crée un dossier autonome, mais ne publie jamais.
- `build.py` génère seulement les fichiers du dossier de jeu qui le contient.
- `publish_variant.py` est la seule commande autorisée à modifier `published-versions.json` et `index.html` racine.
- Un jeu publié ne doit pas importer de code depuis `matrice-slide-ai/`.
- Les variantes déjà publiées ne doivent pas être modifiées pour fabriquer un nouveau jeu.

## Création

Depuis la racine du dépôt :

```bash
python3 matrice-slide-ai/create_variant.py \
  --slug nouveau-jeu \
  --title "Titre public" \
  --storyboard chemin/storyboard.md \
  --slides-dir chemin/assets/slides
```

La commande crée `nouveau-jeu/`, copie les images `slide-*.png`, le storyboard, `slides.json`, `build.py`, les tests et les assets nécessaires.

Si les images source portent un préfixe, le normaliser à la création :

```bash
python3 matrice-slide-ai/create_variant.py \
  --slug checklist-span-operationnel \
  --title "Checklist SPAN opérationnel" \
  --storyboard chemin/storyboard.md \
  --slides-dir chemin/assets/slides \
  --slide-prefix checklist-span-
```

Dans ce cas, `checklist-span-slide-01.png` est copié comme `slide-01.png`.

## Génération

Après avoir vérifié ou complété `slides.json` :

```bash
python3 nouveau-jeu/build.py
scripts/validate_variant.sh nouveau-jeu
```

Le build produit `index.html`, `alternatives.html`, `accessibilite.html`, `alternatives.md`, `README.md` et les archives ZIP dans `assets/downloads/`.

Le découpage optionnel `download_parts` de `variant.json` déclare `filename`, `label`, `first` et `last` pour chaque partie. La partition doit être continue et exhaustive, les noms uniques, et chaque archive strictement sous 100 Mio. La première conserve `<slug>-slides.zip`. Voir [le guide](../GUIDE-REGENERATION-SITES-SLIDES.md#archives-en-plusieurs-parties) pour le format et les contrôles.

Les tests de contrat déduisent le nombre de slides depuis `assets/slides/slide-*.png`. Ils vérifient aussi que le ZIP contient les images courantes, ce qui détecte les ZIP périmés après optimisation des PNG.

### Dimensions et provenance

`variant.json` porte deux objets créés par `create_variant.py` :

- `slide_dimensions` : `width` et `height`, deux entiers positifs. Les adapter avant le build si les images ont une autre taille ;
- `generator_provenance` : `source`, `schema_version` et `build_sha256`, l’empreinte du `build.py` copié. Ces valeurs sont déclaratives : le jeu n’a pas besoin de la matrice pour fonctionner. Si `build.py` est corrigé localement, le build le signale sans bloquer ; ne pas réécrire l’empreinte pour masquer l’écart.

Incrémenter `SCHEMA_VERSION` dans `create_variant.py` quand le schéma de `slides.json` ou de `variant.json` change.

## Publication

Publier seulement après génération et vérifications :

```bash
python3 matrice-slide-ai/publish_variant.py --slug nouveau-jeu
scripts/validate_variant.sh nouveau-jeu
```

La publication refuse un jeu non vérifiable. Si le jeu est valide, elle met à jour le catalogue racine `published-versions.json` puis régénère uniquement `index.html` à la racine.

### Libellé de la tuile d’accueil

Par défaut, la tuile reprend `site_title` depuis `variant.json`. Le champ optionnel `catalog_label` permet d’afficher un libellé propre au catalogue sans modifier le titre interne, le titre du document ni les pages déjà générées. `publish_variant.py` préfère `catalog_label` lorsqu’il est présent et non vide, puis retombe sur `site_title`.

### Dates de publication

Chaque entrée du catalogue porte deux champs de date au format `AAAA-MM-JJ` :

- `date_publication` : jour de la première mise en ligne du jeu. Écrite une fois par `publish_variant.py`, elle n’est plus jamais modifiée ensuite.
- `date_maj` : jour de la dernière republication, écrite seulement si elle diffère de la première publication.

Les tuiles de l’accueil affichent ces dates, sous la forme « Publié le 17 septembre 2026 », complétée par « mis à jour le … » quand les deux diffèrent. Une entrée sans `date_publication` retombe sur le libellé générique, ce qui garde le catalogue lisible même incomplet.

Ces champs ne s’éditent pas à la main. Republier un jeu suffit à faire avancer sa date de mise à jour ; rien ne permet ni ne doit faire reculer sa date de première publication.

Dans `build.py`, `ROOT_CATALOG_BOOTSTRAP` sert seulement de graine de compatibilité si `published-versions.json` n’existe pas encore. Cette constante ne doit pas être modifiée pour publier un jeu.

Avant push, inspecter le diff des documents racine, du catalogue, de l’accueil et du dossier de jeu concerné.

## Fichiers de référence

- `MODE-OPERATOIRE.md` : procédure détaillée de publication avec la matrice.
- `slides.example.json` : schéma complet de `slides.json`.
- `source/storyboard.example.md` : exemple de storyboard.
- `published-versions.example.json` : exemple de catalogue racine.
- `tests/test_matrix_workflow.py` : workflow de création, build et publication séparée.
- `tests/test_site_contracts.py` : contrat des pages générées.
