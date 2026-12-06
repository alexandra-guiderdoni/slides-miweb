# Quinze situations de secours pour l’atelier Opquast

Fiche d’animation pour le transfert, à partir de la minute 40. Recherche dans les discussions publiques de l’atelier V5 (2025-2030), vérifiées le 6 décembre 2026. Les phrases à lire et les observations à comparer sont des mises en situation pédagogiques adaptées des propositions. Les débriefs indiquent ce que les sources permettent d’attribuer à Opquast.

## Utiliser les cartes

- Après une minute sans idée, lire **À lire** au binôme. Si toute la salle hésite, donner le cas 1 à tout le monde et comparer les formulations.
- Utiliser **Relance** si le groupe parle de solution avant d’avoir nommé le problème, ou s’il peine à écrire un contrôle. Les deux observations simulées permettent de commencer le test sans chercher de site réel.
- Faire compléter la [fiche de la règle](../index.html#slide-43), puis faire appliquer le même contrôle aux deux observations par un autre binôme. Demander son verdict et la preuve qui le motive.
- Révéler **Débrief** seulement après le test. La question de restitution est « Que feriez-vous de la proposition, et sur quel constat vous appuyez-vous ? »
- Pour une salle peu technique, commencer par **vidéo flottante**, **résiliation** ou **format de saisie**. Pour travailler la frontière entre constat et preuve, choisir **origine IA** ou **historique des commandes**.

## 1. Une vidéo flottante recouvre le texte

- **À lire.** « Je descends dans un article. Une vidéo s’affiche dans un coin et recouvre une partie du texte. Je dois attendre pour la fermer. »
- **Relance.** « Quel résultat faudrait-il garantir à la personne au moment précis où la vignette apparaît ? »
- **Deux observations.** La fermeture fonctionne dès l’affichage. Sur la seconde maquette, le bouton apparaît après un compte à rebours.
- **Débrief.** Refus le 10 avril 2025 pour doublon avec la règle 156 de la V4, avec une piste d’évolution de la solution. Le contrôle de la règle 161 de la V5 cite expressément les vignettes flottantes et vérifie leur fermeture dès l’affichage. C’est le cas le plus rapide pour faire produire deux verdicts observables. [Discussion V5](https://checklists.opquast.com/workshops/assurance-qualite-web/criterion/54545/) · [Règle V5 n° 161](https://checklists.opquast.com/fr/qualite-numerique/161)

## 2. La résiliation se cache derrière un intitulé ambigu

- **À lire.** « Je veux arrêter mon abonnement. Dans mon compte, je vois “Paramètres de renouvellement” et j’ignore si c’est par là que je dois passer. »
- **Relance.** « Quel besoin formulez-vous : connaître les conditions, trouver le point de départ de la résiliation ou comprendre les étapes ? Quel contrôle correspond à celui que vous retenez ? »
- **Deux observations.** Les conditions sont faciles à trouver, mais le chemin depuis l’espace client est ambigu. Sur la seconde maquette, le lien permet d’identifier la démarche, mais les conditions sont difficiles à trouver.
- **Débrief.** Refus le 10 avril 2025 pour doublon avec la règle 53 de la V4. La règle 54 de la V5 couvre l’information sur les conditions de remboursement et de résiliation. Comparer précisément ce périmètre à l’exigence retenue par le groupe, surtout si elle concerne le repérage de l’action. [Discussion V5](https://checklists.opquast.com/workshops/assurance-qualite-web/criterion/54577/) · [Règle V5 n° 54](https://checklists.opquast.com/fr/qualite-numerique/54)

## 3. Le code de connexion expire sans avertissement

- **À lire.** « J’arrive sur l’écran de connexion avec mon code et je découvre en le saisissant qu’il a expiré. »
- **Relance.** « À quel moment l’information aurait-elle été utile ? Où et quand la chercher pour établir le verdict ? »
- **Deux observations.** La durée est annoncée avant la mise à disposition du code. Sur la seconde maquette, l’interface parle de délai uniquement après expiration.
- **Débrief.** Refus le 10 avril 2025 pour doublon avec la règle 167 de la V4. La fiche de la règle 172 de la V5 couvre explicitement le délai de validité des codes de double authentification. La règle 96 traite du résultat complémentaire, la possibilité de relancer la procédure. [Discussion V5](https://checklists.opquast.com/workshops/assurance-qualite-web/criterion/54561/) · [Règle V5 n° 172](https://checklists.opquast.com/fr/qualite-numerique/172) · [Règle V5 n° 96](https://checklists.opquast.com/fr/qualite-numerique/96)

## 4. Le format de date disparaît pendant la saisie

- **À lire.** « Le champ de date m’indique le format à l’intérieur. Dès que je commence à saisir, l’indication disparaît et je doute de l’ordre des chiffres. »
- **Relance.** « Quel résultat doit rester accessible à la personne en train de remplir le champ ? Quel rôle joue le texte d’exemple dans votre contrôle ? »
- **Deux observations.** L’aide de format est portée par l’étiquette associée au champ. Dans la seconde maquette, elle apparaît uniquement dans le texte indicatif à l’intérieur du champ.
- **Débrief.** Passage en recommandation le 24 avril 2025, avec un complément envisagé à la fiche de la règle 70 de la V4 sur les formats. La fiche V5 n° 72 décrit comment contrôler l’indication du format dans l’étiquette ou via un attribut ARIA. Les groupes peuvent discuter du résultat attendu en s’appuyant sur le cas concret plutôt que d’évaluer tous les usages du texte indicatif. [Discussion V5](https://checklists.opquast.com/workshops/assurance-qualite-web/criterion/54574/) · [Règle V5 n° 72](https://checklists.opquast.com/fr/qualite-numerique/72)

## 5. Une démarche interrompue repart de zéro

- **À lire.** « La dernière étape de ma démarche échoue. Quand je reviens pour la terminer, je dois tout ressaisir. »
- **Relance.** « Votre contrôle simule-t-il un retour à l’étape précédente ou une interruption de la démarche ? Quelles données espérez-vous retrouver dans chaque cas ? »
- **Deux observations.** Les données déjà soumises sont conservées lorsqu’on revient à l’étape précédente. Après interruption et reprise de la démarche, ces données sont perdues.
- **Débrief.** La proposition de reprise après interruption figure dans les recommandations. En juin, le fil soulève la vérifiabilité et envisage un rapprochement avec la règle sur la navigation entre étapes. Le motif final de classement reste indéterminé dans le fil public. La règle 91 de la V5 concerne la navigation dans le processus et les données précédemment soumises. Cela donne deux parcours à contrôler. [Discussion V5](https://checklists.opquast.com/workshops/assurance-qualite-web/criterion/54590/) · [Liste des recommandations](https://checklists.opquast.com/workshops/assurance-qualite-web/recommend/) · [Règle V5 n° 91](https://checklists.opquast.com/fr/qualite-numerique/91)

## 6. L’origine d’un texte reste inconnue

- **À lire.** « Je lis une fiche d’information. J’aimerais savoir si elle a été générée par IA, mais la page ne me renseigne pas sur son origine. »
- **Relance.** « Comment une personne qui audite le service saurait-elle que l’étiquette manque là où elle devrait être affichée ? »
- **Deux observations.** Une fiche affiche une mention d’origine. Une autre n’en comporte aucune et sa provenance est inconnue. Faire distinguer les constats et les conclusions permises.
- **Débrief.** La fiche figure dans la liste des refus et le commentaire du 10 avril 2025 propose de la traiter en recommandation pour défaut de vérifiabilité. L’absence de mention est observable, tandis que l’origine effective du texte reste à établir. [Discussion V5](https://checklists.opquast.com/workshops/assurance-qualite-web/criterion/54556/) · [Liste des refus](https://checklists.opquast.com/workshops/assurance-qualite-web/denied/)

## 7. Une mention d’accessibilité trop vague pour choisir

- **À lire.** « Je dois utiliser une démarche en ligne au clavier. La page indique que le service est accessible et je cherche une information qui me permette de préparer ma démarche. »
- **Relance.** « Quelle information changerait ce que cette personne peut décider ou préparer ? Comment vérifier sa présence, et comment apprécier sa fiabilité ? »
- **Deux observations.** Une page affiche une affirmation générale. Une autre décrit des limites connues et donne une information précise sur le parcours.
- **Débrief.** Passage en recommandation le 2 juillet 2025 après des questions sur la valeur ajoutée. Le fil relève le risque qu’une mention soit facile à trouver mais trop peu étayée pour aider la personne. Ce cas permet de distinguer la présence d’une information, sa précision et la preuve de ce qu’elle affirme. [Discussion V5](https://checklists.opquast.com/workshops/assurance-qualite-web/criterion/54567/)

## 8. L’historique des commandes est impossible à vérifier avec un compte neuf

- **À lire.** « J’ai acheté un produit il y a quelques mois. Je veux retrouver la référence exacte dans mon espace client et je ne sais pas où consulter mes anciennes commandes. »
- **Relance.** « Avec un compte qui n’a jamais commandé, qu’est-ce que votre contrôle pourrait établir ? De quelles données ou de quel compte de test aurait-il besoin ? »
- **Deux observations.** Un compte neuf affiche une rubrique vide. Un compte de démonstration contient une ancienne commande dont la référence est consultable.
- **Débrief.** Le fil indique un consensus fin mai, puis un passage en recommandation le 2 juillet 2025 face aux incertitudes de vérifiabilité et de faisabilité. Un contributeur cite la difficulté d’un contrôle sans commande préalable. L’intérêt utilisateur et les préconditions de l’audit méritent deux examens distincts. [Discussion V5](https://checklists.opquast.com/workshops/assurance-qualite-web/criterion/54539/)

## 9. Des frais de conversion apparaissent après l’achat

- **À lire.** « Je paie sur un site en devise étrangère et je découvre des frais de conversion sur mon relevé. »
- **Relance.** « Qui fixe ces frais dans votre scénario ? Qu’est-ce que le marchand peut connaître et à quel moment peut-il l’indiquer ? »
- **Deux observations.** Le marchand propose lui-même la conversion et documente les frais avant le paiement. Dans l’autre cas, un prestataire externe applique des frais que le marchand ne connaît pas à la validation.
- **Débrief.** Refus le 24 avril 2025. Le commentaire de décision décrit une information trop volatile. Le cas permet d’examiner la portée d’une éventuelle reformulation en distinguant les frais que le service maîtrise et ceux qui dépendent d’un tiers. [Discussion V5](https://checklists.opquast.com/workshops/assurance-qualite-web/criterion/54565/)

## 10. Une estimation carbone pour comparer deux livraisons

- **À lire.** « Deux options de livraison me sont proposées. Je voudrais comparer leur impact, mais je ne sais pas sur quoi me fonder. »
- **Relance.** « Que faudrait-il connaître pour afficher deux estimations comparables ? Quelle partie de votre exigence peut être contrôlée depuis la commande ? »
- **Deux observations.** Une page affiche des estimations reposant sur la même méthode expliquée. Une autre affiche deux valeurs dont on ignore le périmètre de calcul.
- **Débrief.** Passage en recommandation le 10 avril 2025, la mise en œuvre étant jugée irréaliste à ce stade. Le fil soulève aussi le besoin de donner des repères pour que la personne comprenne l’estimation. Le groupe peut distinguer la présence d’un chiffre et la capacité du service à produire une comparaison exploitable. [Discussion V5](https://checklists.opquast.com/workshops/assurance-qualite-web/criterion/54573/)

## 11. Un champ trop petit pour relire son message

- **À lire.** « Je rédige une demande d’assistance. Le champ n’affiche que quelques lignes et je dois faire défiler le texte dans la zone pour relire mon message. »
- **Relance.** « Que cherche à obtenir la personne : pouvoir agrandir elle-même le champ ou disposer d’un espace suffisant pour relire ? Quel test donnerait un verdict différent selon l’exigence choisie ? »
- **Deux observations.** La première zone garde une hauteur fixe et impose un défilement interne. La seconde s’agrandit à mesure que le texte s’allonge. Aucune poignée de redimensionnement n’est visible dans les deux cas.
- **Débrief.** La proposition figure dans les recommandations. En juin 2025, la discussion distingue la gêne d’une hauteur figée et le cas où l’interface s’adapte déjà au texte. Le fil relève une portée jugée limitée. L’exercice montre comment une exigence centrée sur un mécanisme peut traiter différemment deux interfaces qui répondent au même besoin. [Discussion V5](https://checklists.opquast.com/workshops/assurance-qualite-web/criterion/54586/)

## 12. Une suppression dont on ignore si elle est définitive

- **À lire.** « Je clique sur “Supprimer” pour un document. Il disparaît de la liste et j’ignore si je peux le récupérer. »
- **Relance.** « Quelle différence feriez-vous entre une confirmation avant l’action et la possibilité d’annuler après ? Qu’est-ce que l’interface permet de vérifier dans chaque cas ? »
- **Deux observations.** Un document rejoint une corbeille et peut être restauré. Dans l’autre cas, l’interface annonce une suppression définitive et demande une confirmation, mais l’état des copies côté service reste inconnu.
- **Débrief.** La proposition figure dans les recommandations. Le fil d’avril 2025 relève la difficulté de déterminer qu’une action est effectivement irréversible à partir de l’interface. On peut constater le dialogue de confirmation et essayer une restauration lorsqu’elle est proposée. La conservation éventuelle de copies est une question distincte. [Discussion V5](https://checklists.opquast.com/workshops/assurance-qualite-web/criterion/54579/)

## 13. Le contenu principal est difficile à atteindre au lecteur d’écran

- **À lire.** « J’ouvre une fiche au lecteur d’écran et je cherche sa région principale. Je trouve le menu, mais aucun repère ne m’amène directement à la fiche. »
- **Relance.** « Que vérifiez-vous dans la liste des régions du lecteur d’écran ? Quel autre test permettrait de vérifier un accès rapide au contenu ? »
- **Deux observations.** Une page expose une région principale, mais elle ne propose pas de lien d’évitement. La seconde offre un lien d’évitement fonctionnel, mais la région principale n’est pas identifiée.
- **Débrief.** La proposition figure dans les recommandations. Le compte rendu du 23 mai 2025 rapporte une absence de consensus, avec un avis majoritaire jugeant la proposition trop centrée sur l’accessibilité pour ce socle. Le fil public ne donne pas de motif distinct pour le classement final. La règle 164 de la V5 traite des liens d’accès rapide. Les deux moyens de navigation se vérifient séparément. [Discussion V5](https://checklists.opquast.com/workshops/assurance-qualite-web/criterion/54576/) · [Règle V5 n° 164](https://checklists.opquast.com/fr/qualite-numerique/164)

## 14. Le transporteur est inconnu au moment de commander

- **À lire.** « J’ai déjà eu du mal à récupérer des colis avec certains transporteurs. Avant de commander, j’aimerais savoir qui livrera mon panier. »
- **Relance.** « À quel moment le marchand connaît-il le transporteur effectivement choisi ? Que peut-il annoncer quand ce choix est fait après le paiement ? »
- **Deux observations.** Un marchand indique avant validation le transporteur qui prendra le colis en charge. Une place de marché choisit son transporteur après avoir regroupé les articles et indique seulement le mode de livraison au moment de la commande.
- **Débrief.** Passage en recommandation le 10 avril 2025. Le fil cite des places de marché où l’identification préalable du transporteur est difficile à mettre en œuvre. Le binôme peut examiner à quel périmètre limiter la proposition et comment en prouver le respect. [Discussion V5](https://checklists.opquast.com/workshops/assurance-qualite-web/criterion/54537/)

## 15. La version des conditions acceptées est difficile à retrouver

- **À lire.** « Je reviens plusieurs mois après ma commande. Le lien du site ouvre les conditions actuelles et je cherche à identifier celles qui m’avaient été présentées à l’époque. »
- **Relance.** « Un lien vers les conditions suffit-il pour répondre au besoin ? Quels indices permettraient d’identifier la version et de la rapprocher de la commande ? »
- **Deux observations.** Un lien permanent ouvre toujours la dernière version, sans repère de version. Dans la seconde maquette, les conditions portent une date et un numéro de version, et le récapitulatif de commande mentionne cette version.
- **Débrief.** La proposition figure dans les recommandations. Le 2 juillet 2025, un commentaire renvoie à la fiche sur la disponibilité des conditions de vente. La règle 46 de la V5 contrôle l’accès aux conditions depuis toutes les pages. Sa solution technique recommande aussi de dater et de versionner les documents contractuels. Le rapprochement avec une commande passée est ici une piste de l’exercice. [Discussion V5](https://checklists.opquast.com/workshops/assurance-qualite-web/criterion/54585/) · [Règle V5 n° 46](https://checklists.opquast.com/fr/qualite-numerique/46)

## Pour conclure le travail d’un binôme

Faire compléter « Nous proposons de ___, parce qu’en appliquant notre contrôle à ___, nous avons constaté ___ ». Les issues possibles sont de garder la proposition pour examen, de la préciser, d’enrichir une règle existante ou d’en faire une recommandation. Pour prolonger la recherche, consulter les listes publiques et ouvrir les discussions individuelles afin de confirmer les motifs. [Atelier V5 et ses six exigences](https://checklists.opquast.com/workshops/assurance-qualite-web/) · [Liste des refus](https://checklists.opquast.com/workshops/assurance-qualite-web/denied/) · [Liste des recommandations](https://checklists.opquast.com/workshops/assurance-qualite-web/recommend/)
