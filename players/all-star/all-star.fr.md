# Équipe All-star

Une fois par saison, le jeu choisit 18 joueurs pour l'équipe All-star. Ils peuvent venir de votre club, des autres clubs du championnat ou de clubs étrangers. Cette page explique comment chaque poste est jugé et ce qu'une convocation apporte vraiment à un joueur.

En bref :

- le jeu compare des **résultats de la saison en cours** : buts encaissés, buts et passes décisives, selon le poste ;
- le [type du joueur](../../players/player-types/), ses aptitudes et son potentiel ne jouent **aucun rôle** pour les joueurs de votre club et des autres clubs du championnat ;
- un joueur de votre club convoqué revient environ **une demi-saison à une saison en arrière** sur sa courbe de potentiel.

## Quand cela se passe

| Semaine | Ce qui se passe |
|---|---|
| 1re semaine de mars | Les 18 joueurs sont choisis, puis annoncés |
| 2e semaine de mars | Match amical All-star. L'effet sur le potentiel est appliqué à ce moment-là |

Seul ce qui a été joué avant la 1re semaine de mars compte. Les buts marqués dans les dernières semaines de la saison arrivent trop tard.

<!-- detailed -->
Une saison compte 48 semaines, à partir de la 1re semaine de juin (semaine `0`). Le choix est fait à l'entrée dans la semaine `36` et le match amical a lieu en semaine `37`. À ce moment, la Ligue Pro1 a joué 19 de ses 22 journées et la Ligue Pro2 23 de ses 28 journées.
<!-- /detailed -->

## Qui peut être choisi

Un joueur doit remplir toutes ces conditions :

- son club est en **Ligue Pro1** ou en **Ligue Pro2**, ou fait partie des clubs étrangers. La Ligue Débutants et la Ligue Espoirs sont exclues ;
- il n'est **pas blessé** au moment du choix ;
- il a joué assez de matchs officiels : au moins **9** en Ligue Pro1 ou **11** en Ligue Pro2. Les matchs de trophée comptent aussi ;
- il n'a **pas changé de ligue en cours de saison** après y avoir déjà joué. Un joueur acheté à un club d'une autre ligue ne peut pas être choisi avant la saison suivante ;
- il ne joue pas dans le club étranger que l'équipe All-star doit affronter cette année-là.

Il n'y a aucune limite au nombre de joueurs d'un même club, le vôtre compris.

<!-- detailed -->
- Le minimum est la moitié des journées de ligue déjà jouées, arrondie à l'inférieur : $\lfloor 19/2 \rfloor = 9$ et $\lfloor 23/2 \rfloor = 11$. Comme les matchs de trophée comptent dans les matchs joués alors que le minimum ne dépend que des journées de ligue, les coupes aident à atteindre ce seuil.
- Pour un club étranger, le minimum est la moitié des matchs enregistrés pour le club du joueur pendant qu'il était disponible. Lorsqu'un club étranger n'a aucun match enregistré, le minimum vaut `0` : tous ses joueurs en bonne santé sont donc éligibles.
- Un remplaçant qui entre en jeu est crédité d'un match, comme un titulaire.
- L'adversaire de l'équipe All-star est tiré au sort parmi 7 clubs étrangers.
- Le jeu exclut aussi les joueurs qui portent une marque particulière dans la base de données. Aucun de ses 1 000 joueurs ne l'a : cela n'arrive donc jamais avec les données d'origine.
<!-- /detailed -->

## Comment chaque poste est jugé

Le jeu donne à chaque joueur une note qui dépend de son poste, puis prend les meilleurs de chaque groupe. Le poste est celui de sa fiche, pas la place que vous lui donnez dans la composition.

| Poste | Places | Ce qui compte |
|---|---:|---|
| GK | 2 | Encaisser le moins de buts possible par match |
| DF | 6 | Encaisser peu de buts par match, **plus** ses buts et ses passes décisives |
| MF | 7 | Les buts **et** les passes décisives, à valeur égale |
| FW | 3 | Les buts **uniquement** |

- **Les gardiens et les défenseurs** sont jugés sur les buts que leur équipe encaisse dans les matchs qu'ils jouent. Les tacles, les interceptions et les arrêts ne sont pas comptés.
- **Un défenseur gagne beaucoup à attaquer.** Un but ou une passe décisive vaut autant que baisser sa moyenne de 0,2 but encaissé par match.
- **Les passes décisives d'un attaquant ne valent rien.** Seul un milieu ou un défenseur en profite.
- **Un milieu défensif est désavantagé** : rien dans sa note ne récompense la défense.
- Si deux joueurs ont la même note, celui qui a joué le plus de matchs passe devant.

### La Ligue Pro2 compte pour un tiers

La note d'un joueur de Ligue Pro2 est **divisée par trois**. Un attaquant qui y marque 24 buts vaut autant qu'un attaquant à 8 buts en Ligue Pro1. Pour un gardien ou un défenseur, être choisi depuis la Ligue Pro2 est presque impossible.

<!-- detailed -->
### Formules

Avec $G$ les buts, $A$ les passes décisives, $C$ les buts encaissés par l'équipe dans ses matchs et $M$ les matchs joués, dans tous les matchs officiels de la saison :

| Poste | Note en Ligue Pro1 |
|---|---|
| GK | $100 - \lfloor 20C / M \rfloor$ |
| DF | $100 - \lfloor 5C / M \rfloor + G + A$ |
| MF | $G + A$ |
| FW | $G$ |

En Ligue Pro2, le résultat est divisé par 3 et la partie décimale est supprimée. La note est ensuite limitée entre 0 et 127 :

- **Les gardiens** perdent 1 point tous les 0,05 but encaissé par match et tombent à `0` dès 5,0 buts encaissés par match. Un gardien de Ligue Pro1 ne peut jamais dépasser `100`, tandis que même un gardien parfait de Ligue Pro2 plafonne à $\lfloor 100 / 3 \rfloor = 33$ (battu par n'importe quel gardien de Ligue Pro1 encaissant moins de 3,35 buts par match).
- **Les défenseurs** perdent 1 point tous les 0,20 but encaissé par match, soit quatre fois moins que les gardiens. Un défenseur très décisif de Ligue Pro1 peut atteindre le plafond de `127`, au-delà duquel des buts ou passes supplémentaires n'ont plus d'effet.

Le classement final utilise un seul nombre, qui donne la priorité à la note, puis aux matchs joués :

$$256 \times \text{note} + \min(5M,\ 255)$$

Le départage sature à 51 matchs joués (jamais atteint avant mars) : chaque apparition compte donc. À note égale, un joueur du championnat devance un joueur de club étranger, qui a presque toujours `0` match enregistré.

Les joueurs les mieux classés de chaque groupe composent le onze titulaire (en 4-4-2 : 1 GK, 4 DF, 4 MF et 2 FW), et les 7 autres commencent sur le banc.

Un remplaçant se voit compter tous les buts encaissés par son équipe dans le match, même ceux d'avant son entrée.
<!-- /detailed -->

## Les joueurs des clubs étrangers

Les clubs étrangers jouent très peu de matchs suivis par le jeu : leurs joueurs ne sont donc pas jugés sur leurs résultats. Leur note vient de **leurs aptitudes pour leur poste, avec une grande part de hasard**.

Leur nombre est limité : au maximum **1 GK, 2 DF, 2 MF et 1 FW**. Au moins 12 des 18 places vont donc aux clubs de Ligue Pro1 et de Ligue Pro2, tant qu'assez de joueurs remplissent les conditions.

<!-- detailed -->
Chacune des 10 aptitudes internes de base a un niveau de 0 à 5, qui vaut 0, 20, 40, 60, 80 ou 100. Une moyenne pondérée selon le poste (chaque colonne totalise 64) donne une qualité $Q$ de 0 à 100 :

| Aptitude interne | GK | DF | MF | FW |
|---|---:|---:|---:|---:|
| Précision de tir | 0 | 2 | 5 | 12 |
| Puissance de tir | 10 | 3 | 4 | 11 |
| Vitesse | 10 | 10 | 7 | 5 |
| Endurance | 0 | 5 | 15 | 2 |
| Dribble | 8 | 2 | 10 | 5 |
| Tacle | 7 | 10 | 6 | 0 |
| Passe | 10 | 2 | 5 | 8 |
| Ténacité | 1 | 12 | 5 | 10 |
| Puissance de saut | 10 | 10 | 2 | 3 |
| Volonté | 8 | 8 | 5 | 8 |

Le jeu tire ensuite $x$ au hasard entre $Q/2$ et $Q$ :

| Poste | Note d'un joueur à l'étranger |
|---|---|
| GK, DF | $1{,}4 \times x$ |
| MF, FW | $0{,}015 \times R \times x$, soit environ $0{,}285 \times x$ |

$R$ est le nombre de journées de Ligue Pro1 jouées, 19 à ce moment-là. La note suit ainsi le nombre de buts marqués dans le championnat.

Comme un gardien étranger avec $Q = 80$ peut tirer une note jusqu'à `112` alors qu'un gardien de Ligue Pro1 ne peut jamais dépasser `100`, les clubs étrangers remplissent presque toujours leur quota de 1 GK et 2 DF.
<!-- /detailed -->

## Ce qu'apporte une convocation

### Remonter l'horloge du potentiel

Le potentiel d'un joueur de votre club suit une courbe : il monte, reste à son maximum, puis descend. Ce qui le fait avancer sur cette courbe, c'est **le temps passé dans votre club**, qui fonctionne comme une horloge démarrée le jour de son arrivée.

| Événement | Effet sur l'horloge |
|---|---|
| Chaque semaine | Avance de 1 semaine |
| Retour de blessure | Avance de 4 à 16 semaines de plus |
| **Convocation All-star** | **Recule de 24 à 48 semaines** |

Une saison dure 48 semaines. Un joueur convoqué **chaque saison** ne vieillit donc que de 12 semaines par an en moyenne au lieu de 48 : son maximum dure environ quatre fois plus longtemps.

Le résultat dépend de l'endroit où il se trouve sur sa courbe :

- **Potentiel en baisse :** la barre remonte, souvent d'un à trois niveaux. Si le déclin vient de commencer, la flèche peut redevenir ascendante.
- **Potentiel au maximum :** rien de visible, mais le déclin est repoussé.
- **Potentiel encore en hausse :** le joueur revient à une étape précédente. La barre peut **baisser un peu** au début, et son maximum arrive plus tard.

L'horloge ne descend jamais plus bas que le jour de son arrivée.

<!-- detailed -->
La valeur est tirée au hasard pour chaque joueur, de 24 à 48 semaines, avec la même probabilité pour chacune (moyenne : 36). L'horloge va de 0 à 384 semaines, soit 8 saisons, et le potentiel change par étapes de 12 semaines. Une convocation vaut donc de 2 à 4 étapes.

Chaque joueur possède une courbe de montée et une courbe de descente, choisies chacune parmi 6 modèles. La courbe de descente décide du début du déclin :

| Courbe de descente | Début du déclin après | Joueurs dans la base de données |
|---:|---|---:|
| 0 | 84 semaines (1,75 saison) | 105 |
| 1 | 120 semaines (2,5 saisons) | 176 |
| 2 | 120 semaines (2,5 saisons) | 243 |
| 3 | 156 semaines (3,25 saisons) | 267 |
| 4 | 240 semaines (5 saisons) | 150 |
| 5 | 276 semaines (5,75 saisons) | 59 |

Le potentiel est un pourcentage appliqué aux gains d'aptitudes à l'entraînement, avec un minimum de 20 %. La barre affiche un niveau par tranche de 10 points.
<!-- /detailed -->

### Ce qu'une convocation ne fait pas

- Elle n'ajoute rien directement aux aptitudes : un potentiel plus élevé rend seulement les entraînements suivants plus efficaces.
- Elle ne prive pas votre club du joueur pour ses matchs.
- Elle n'a aucun effet durable sur les joueurs des autres clubs : seuls ceux de votre club possèdent cette horloge.

Un joueur doit encore être dans votre club la semaine du match amical pour en profiter.

## Entraîner l'équipe All-star

Le jeu peut vous proposer d'entraîner l'équipe All-star pour le match amical. Pour cela, il faut :

1. jouer une saison en Ligue Pro1 alors que vous n'y étiez pas la saison précédente ;
2. finir cette saison dans les **6 premiers**.

La proposition arrive la saison suivante, la semaine du match amical. Une fois acceptée, elle ne revient plus jamais dans cette partie. Si vous la refusez (la secrétaire insiste une fois avant d'abandonner), rester en Ligue Pro1 ne la fera pas revenir : il faudrait redescendre en Ligue Pro2, remonter en Ligue Pro1 et finir de nouveau dans les 6 premiers.

**Avant d'accepter, pensez aux convocations.** En tant qu'entraîneur, vous pouvez remplacer les joueurs choisis. La liste contient les joueurs en bonne santé de tous les clubs, le vôtre compris, sans condition de résultats ni de ligue. L'effet sur le potentiel va aux joueurs présents dans l'équipe **après** vos changements : c'est l'occasion de l'offrir aux joueurs de votre effectif dont le potentiel baisse.

Le résultat du match ne change pas l'effet sur le potentiel. Refuser le poste ne l'annule pas non plus pour vos joueurs déjà choisis.

## Comment faire choisir vos joueurs

- **Jouez en Ligue Pro1.** C'est de loin la condition la plus importante.
- **Attaquants :** concentrez les buts sur un ou deux joueurs plutôt que de les répartir entre quatre.
- **Milieux :** un milieu offensif qui marque et fait marquer a les meilleures chances.
- **Défenseurs :** à solidité égale, faites-les monter et confiez-leur les coups de pied arrêtés.
- **Gardien :** il dépend de la défense de toute l'équipe.
- **Donnez assez de temps de jeu** avant mars, et évitez les blessures : un joueur blessé est exclu et son potentiel vieillit plus vite.
