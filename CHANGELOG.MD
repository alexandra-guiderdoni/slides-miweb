# Changelog

## 2027-01-01

- Validateur HTML `vnu-jar` mis à jour de 26.6.24 à 26.12.22 : cette version corrige la faille CVE-2026-161211, qui touche le validateur lancé comme service web. Ce dépôt l’utilise en ligne de commande, mode non touché. Contrôles identiques avant et après sur les 40 jeux et les 121 pages.
- « Navigation 360 » (`navigation-opquast-v5-360`), corrigée en place : conséquences absentes des règles 153, 155, 169 et 170 retirées des slides 3, 4 et 9 (image comprise), titres de notes trop vagues remplacés sur dix slides. La slide 25 garde le risque d’abandon, cité par les règles 89 à 91. Publication autorisée par Alex (#9).
- « Nouveautés d’Opquast V5 », notes des slides 6 et 7 corrigées en place : la garantie des règles 96 et 97 se limite à leur contrôle officiel, et les conseils de la fiche sont présentés à part comme des conseils. Images inchangées. Publication autorisée par Alex (#7).
- « Opquast - la qualité web qui se vérifie » (`opquast-miweb`), slides 40, 41, 42 et 44 retouchées en place d’après le site officiel d’Opquast : 14 heures de formation au lieu de 12 à 14, au moins 80 % au lieu de plus de 80 %, 120 ou 125 questions sans mention de brouillon, 485 euros HT au lieu de 450. Textes, notes et précisions sourcées ajustés ; dimensions réelles des images déclarées et fichiers cachés exclus de l’inventaire des sources. Publication autorisée par Alex (#3).
- « Données personnelles selon Opquast V5 », images retouchées en place : numéros de règles remis sur la bonne étape dans les slides 6 (18), 8 (20 et 21) et 19 (173 à 176) ; la slide 19 ne dit plus que la confirmation de l’inscription ne passe pas par e-mail ; rectangle transparent de l’en-tête rempli dans les slides 2 à 15. Descriptions, transcriptions et notes ajustées ; la slide 2 déclare les règles 204 et 26 citées dans ses notes. Décision d’Alex (#6).
- « Newsletter et qualité numérique selon Opquast V5 », notes orales : la slide 1 place la fréquence d’envoi avant l’abonnement (règle 179) ; les slides 14 et 17 ne promettent plus d’indépendance face aux algorithmes, de GEO, de baisse des sanctions RGPD ni d’E-E-A-T, et la délivrabilité est rattachée à la seule règle 217 ; la slide 15 ne contient plus de consigne à l’animateur. Correction en place décidée par Alex ; images et transcriptions inchangées (#4).
- « Internationalisation selon Opquast V5 - V2 », slide 3 : la transcription demande désormais l’indicatif devant chaque numéro de téléphone, comme l’image, les notes orales et le contrôle officiel de la règle 128 ; elle signale que la fiche évoque aussi une mention générale. Correction en place décidée par Alex ; images et notes inchangées (#8).
- « Contenus Opquast V5 - série 360 », notes orales : la slide 3 n’attribue plus à la règle 1 un risque d’abandon absent de la fiche officielle ; le titre « Résultat attendu » de la slide 12 devient « Cinq capacités pour l’utilisateur », en accord avec l’écran. Correction en place décidée par Alex ; images et autres textes inchangés (#10).
- Publication de « Images et médias selon Opquast V5 - V2 » : 15 slides, mêmes images que la première version. Les valeurs du graphique (100, 125, 145 et 180) et les seuils de la règle 126 (animation de plus de 5 secondes, son de plus de 3 secondes) figurent désormais dans les transcriptions et les notes ; notes orales réécrites, alternatives revues et liens vers les fiches officielles ajoutés. Quatre défauts d’image conservés sont consignés dans `source/relecture.md`. La première version est retirée du site et du catalogue, à la demande d’Alex ; elle reste consultable dans l’historique Git. Ce jeu devient le dernier inscrit au catalogue (#5).
- Matrice, pour les futurs jeux seulement : le message à retenir est aussi publié dans la présentation, et le build refuse sa répétition dans la transcription ; la taille réelle de chaque PNG est contrôlée face à `slide_dimensions` ; le nouveau champ obligatoire `donnees_a_transcrire` doit se retrouver dans la transcription ; les fichiers cachés et les caches ne figurent plus dans le README généré ; `variant.json` garde l’empreinte du générateur copié. Les jeux déjà publiés conservent leur générateur (#11).

## 2026-11-08

- Audit ShipGuard des refontes Formulaires et Identification et contact : 105 PNG inspectés individuellement. Formulaires S33 : alternative courte simplifiée, description et Lecture du visuel corrigées pour nommer l’ordinateur portable. S23 : trois éditions ImageGen rejetées, guillemets non corrigés et image initiale conservée. Les douze repères du grand cas S59 et les storyboards de refonte absents des sources publiées restent à décider dans le run `audit-20261108-1445565860-5fa54243` ; notes, textes visibles, règles, sources et images publiées inchangés.
- Refonte des images de « Formulaires selon Opquast V5 » : les 63 slides deviennent des scènes illustrées avec les personnages de Présentation ; textes affichés, notes du présentateur et liens de règles inchangés, descriptions des images réécrites.
- Refonte des images d’« Identification et contact selon Opquast V5 » : les 42 slides deviennent des scènes illustrées avec les personnages de Présentation ; textes affichés, notes du présentateur et liens de règles inchangés, descriptions des images réécrites.
- Corrections de « Structure et code selon Opquast V5 » après revue ShipGuard : notes orales des slides 6, 20, 21, 30 et 32 sans remarque de relecture et fidèles au livre (date par le code seulement, redirection HTTP distincte du rafraîchissement côté client, exception du menu applicatif dans le corrigé B) ; descriptions des slides 3, 17 et 21 alignées sur les images. Générateur de la matrice : le refus d’une image en double compare le nom porté dans l’archive, plus la seule chaîne du chemin ; test ajouté, rouge avant le correctif.
- Publication de « Structure et code selon Opquast V5 » : 38 slides couvrant les 15 règles Structure et code 231 à 245, en cinq actes après l’introduction (caractères et dates, structure du contenu, garder la main, documents PDF, tableaux), avec quatre checkpoints, cinq distinctions, une évaluation finale en huit questions et un grand cas corrigé. Scènes illustrées avec les personnages de Présentation, au même niveau de qualité. Deux accordéons par slide, sans numéro de règle à l’oral, et liens vers les fiches officielles ; ce jeu devient le dernier inscrit au catalogue.
- « Identification et contact selon Opquast V5 », slide 42 : le lien du glossaire menait à une page introuvable sans connexion ; il pointe désormais vers l’accueil public du site de formation Opquast, comme l’indique la slide.
- « Présentation selon Opquast V5 », suite de la revue ShipGuard : la slide 31 affiche désormais un CSS valide, `@media print {`, `nav { display: none; }`, `}` (image retouchée par ImageGen, décision d’Alex) ; les notes de la correction du grand cas précisent que la petite cible se confirme par un relevé sous 44 × 44 pixels, celles du grand cas qu’un défaut repéré à l’œil se confirme par une mesure. Le README racine liste « Des liens accessibles » et ne cite plus « Comment se construit une règle Opquast ? », retiré du catalogue le 12 octobre.
- Générateur de la matrice : deux slides ne peuvent plus partager une image, une règle ne peut plus être déclarée deux fois dans une slide, et une écriture de page qui échoue ne laisse plus de fichier temporaire. Trois tests ajoutés, rouges avant le correctif. Les jeux déjà publiés gardent leur propre générateur.
- Corrections de « Présentation selon Opquast V5 » après revue ShipGuard : les alternatives courtes des slides 18, 23 et 29 ne portent plus de remarque de contrôle ; la slide 25 explique que « Reliure » s’affiche dans une police de remplacement faute de la police prévue ; la slide 26 suit le contrôle du livre (tout le code CSS et le HTML, y compris tout autre équivalent de text-align: justify) ; la slide 3 parle de cinq angles de lecture, pour ne plus se confondre avec les cinq gestes de la slide 6 ; l’accroche du jeu reprend ses actes.
- Publication de « Présentation selon Opquast V5 » : 40 slides couvrant les 17 règles Présentation 180 à 196, en six actes après l’introduction, avec quatre checkpoints, cinq distinctions, une évaluation finale en huit questions et un grand cas corrigé. Scènes illustrées avec personnages récurrents, au niveau de Sécurité v4. Deux accordéons par slide, description détaillée et discours oral sans numéros de règle, et liens vers les fiches officielles des règles ; ce jeu devient le dernier inscrit au catalogue.

## 2026-11-07

- Corrections de « Identification et contact selon Opquast V5 » après revue ShipGuard : la slide 31 lie aussi la règle 85 qu’elle affiche ; les descriptions et transcriptions des slides 3 à 6, 11, 16, 21, 28, 39 et 42 ne portent plus de remarques de contrôle (points finaux, corrigé visible). `scripts/check_notes_orales_opquast.py` détecte un badge « R. » inclus dans un texte plus long et signale sans planter des `textes_visibles` ou des `regles` mal formés.
- « Identification et contact selon Opquast V5 » : 29 slides publient désormais les liens vers les fiches officielles de leurs règles (badges, corrigés des checkpoints et de l’évaluation, règles connexes, correction du grand cas), dans la présentation et les alternatives.
- `scripts/check_notes_orales_opquast.py` : une slide portant un badge « R. 101 » ou « R. 101 · 106 · 114 » doit déclarer chaque numéro dans `regles`, avec sa fiche dans `sources` ; les paires règle-source sont aussi contrôlées (même longueur, URL correspondant au numéro). Les badges « Règle 216 » des séries antérieures ne sont pas concernés.
- Publication de « Identification et contact selon Opquast V5 » : 42 slides couvrant les 17 règles Identification et contact 99 à 115, en cinq actes après l’introduction, avec quatre checkpoints, une évaluation finale en huit questions et un grand cas corrigé. Deux accordéons par slide, description détaillée et discours oral sans numéros de règle ; ce jeu devient le dernier inscrit au catalogue.
- Corrections de « Formulaires selon Opquast V5 » après revue ShipGuard : chaque slide liée à des règles publie désormais les liens vers leurs fiches officielles Opquast, dans la présentation et les alternatives ; les liens de téléchargement indiquent le format et le poids de l’archive (ZIP, 64 Mo), y compris dans le pied de page de l’accueil. Slide 23 retouchée : l’exemple affiche `autocomplete="tel"` avec deux guillemets droits. Titres des slides 36 et 49 au tiret simple, messages à retenir propres à chaque partie de l’évaluation finale, chapô des alternatives sans répétition du titre. L’entrée du 6 novembre est rectifiée : trois checkpoints, et des accordéons description détaillée et discours oral.
- Générateur de la matrice : contrôle de l’appariement des règles et de leurs sources, validation des valeurs de `variant.json`, suppression des archives obsolètes, écriture atomique des pages, erreurs de données signalées sans trace Python, sources en sous-dossier listées dans le README du jeu, liens nus suivis d’une parenthèse correctement délimités, et tests de fraîcheur des pages publiées et de cohérence entre textes visibles et transcription. Les jeux déjà publiés gardent leur propre générateur.

## 2026-11-06

- Publication de « Formulaires selon Opquast V5 » : 63 slides couvrant les 30 règles Formulaires 69 à 98, en six actes, avec trois checkpoints, une évaluation finale en seize questions et un grand cas corrigé. Deux accordéons par slide, description détaillée et discours oral, relus de façon croisée ; ce jeu devient le dernier inscrit au catalogue.

## 2026-10-04

- Publication de « Liens et PDF selon Opquast V5 » : 20 slides, dont 9 annexes, avec transcription descriptive et discours oral par slide.
- Publication de « Octobre, Web et accessibilité » : 5 slides avec deux accordéons par slide ; ce jeu devient le dernier inscrit au catalogue.
- Déplacement des tuiles « Liens et PDF » et « Octobre » avant les jeux IGPDE sur l'accueil, sans changer le catalogue ni les liens du dernier jeu.

## 2026-09-28

- Publication de `navigation-opquast-v5` sur l'accueil racine : dix-neuvième entrée du catalogue, README racine mis à jour.
- Ajout du jeu `navigation-opquast-v5` : 40 visuels, règles Opquast 153 à 171.
- Correction locale des dimensions intrinsèques des images : `build.py` lit l'en-tête PNG au lieu d'annoncer 1672 par 941 en dur, et le test de contrat compare les dimensions déclarées aux fichiers réels.
- Correction locale de la linkification des adresses HTTPS : l'hôte doit commencer par un caractère alphanumérique, une adresse tronquée ne produit plus de `href` invalide.
- Implémentation locale du `PRD-009` : optimisation sans perte des images de slides.
- Création du `PRD-009` sur l'optimisation sans perte des images de slides.

## 2026-07-01

- Alignement documentaire local : `PRD-001` à `PRD-008` marqués selon leur état d'implémentation locale.
- Implémentation locale du `PRD-008` : fallback Markdown visuel compatible avec le rapport francisé.
- Création du `PRD-008` sur le fallback Markdown du rapport visuel francisé.
- Correction locale de `SG-Z4-005` : les README générés listent seulement les fichiers réellement présents dans `source/`.
- Implémentation locale du `PRD-007` : nettoyage de `slides=all` à la sortie du mode toutes slides.
- Création du `PRD-007` sur le nettoyage du paramètre `slides=all` à la sortie du mode toutes slides.

## 2026-06-30

- Implémentation locale du `PRD-006` : ZIPs déterministes et liens de téléchargement vérifiés.
- Création du `PRD-006` sur les ZIPs déterministes et les liens de téléchargement.
- Implémentation locale du `PRD-005` : typage strict de `slides.json`.
- Précision du `PRD-005` sur le contrat d'erreur `slides.json` pour `numero`.
- Création du `PRD-005` sur le typage strict de `slides.json`.
- Implémentation locale du `PRD-004` : confinement des images `slides.json` sous `assets/slides/`.
- Création du `PRD-004` sur le confinement des images déclarées dans `slides.json`.
- Implémentation locale du `PRD-003` : validation HTML par dépendances npm racine verrouillées.
- Création du `PRD-003` sur la validation npm verrouillée des variantes.
- Création du `PRD-002` sur la publication centralisée de l'accueil racine.
- Précision du `PRD-001` avec le contrat d'implémentation du garde de fraîcheur des artefacts générés.
- Création du `PRD-001` sur le garde de publication des artefacts générés avant mise à jour de l'accueil racine.
