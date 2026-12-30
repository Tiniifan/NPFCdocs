# Compétences spéciales et célébrations de but

Certains combos spéciaux font plus qu'augmenter les aptitudes et déplacer le [type](../../players/player-types/) d'un joueur : ils lui apprennent de manière définitive une **compétence** cachée ou une **célébration de but** qu'il peut ensuite utiliser en match.

Aucune d'elles n'apparaît sur la fiche du joueur. Il n'y a aucune limite d'emplacements, et un joueur peut toutes les apprendre.

<!-- detailed -->
Chaque joueur possède deux masques de bits cachés : un masque de 16 bits pour les compétences de match (bits `0` à `13`, les bits `14` et `15` étant inutilisés) et un masque de 8 bits pour les célébrations de but (bits `0` à `5`, les bits `6` et `7` étant inutilisés). Comme chaque compétence dispose de son propre bit, en apprendre une n'en chasse jamais une autre.
<!-- /detailed -->

## Comment fonctionne l'apprentissage

- **Une seule séance suffit.** Un joueur apprend une compétence ou une célébration dès la toute première fois qu'il effectue le combo spécial correspondant en entraînement manuel. Répéter le combo continue d'augmenter les aptitudes et de modifier les poids de type, mais ne renforce pas la compétence elle-même.
- **Chaque recrue part de zéro.** Les joueurs qui rejoignent votre club — au début de la partie ou lors des transferts — commencent sans aucune compétence ni célébration spéciale, et ne peuvent les acquérir que par l'entraînement manuel.
- **Restriction de gardien.** **Gardien à l'attaque** ne peut être déclenché que par un gardien de but. Tous les autres combos qui donnent une compétence peuvent être effectués par n'importe quel joueur, gardiens compris.

<!-- detailed -->
Dans la base de données des joueurs, 628 joueurs sur 1 000 possèdent entre 1 et 6 compétences de match innées (et aucune célébration spéciale). Toutefois, ces compétences innées ne sont chargées que pour les équipes adverses en match. Lorsqu'un joueur rejoint votre effectif, sa fiche est entièrement remise à zéro avant le tirage de ses aptitudes de base : les compétences innées ne sont jamais recopiées.
<!-- /detailed -->

## Limites et remplacement des compétences

Il n'y a **aucune limite** au nombre de compétences ou de célébrations qu'un joueur peut posséder :

- Un joueur de champ peut apprendre en même temps les **13** compétences de joueur de champ et les **6** célébrations de but (19 au total).
- Un gardien de but peut apprendre les **20** (y compris **Gardien à l'attaque**).

Comme il n'y a aucun plafond, il n'est jamais nécessaire de faire de la place pour une nouvelle compétence. Une fois apprise, une compétence ou une célébration est **définitive** : elle ne peut ni être oubliée, ni être retirée, ni être écrasée sur ce joueur.

Deux cas particuliers fonctionnent différemment :

- **Capitaine** s'applique à toute l'équipe. Plusieurs joueurs peuvent effectuer le combo **Capitaine**, mais seul le joueur qui l'a fait le **plus récemment** est désigné capitaine du club. Entraîner **Capitaine** sur un autre joueur remplace donc le capitaine précédent.
- **Les célébrations de but** sont tirées au sort. Apprendre une nouvelle célébration ne remplace pas les précédentes. À la place, lorsque le joueur célèbre un but, le jeu choisit l'une de ses célébrations apprises avec la même probabilité pour chacune. Dès qu'un joueur connaît au moins une célébration spéciale, il n'utilise plus les trois célébrations par défaut.

## Compétences de match

La table des combos contient **14** compétences de match : **11** ont un effet direct en match, **1** désigne le capitaine de l'équipe et **2** sont enregistrées sur le joueur sans jamais être vérifiées pendant le jeu.

### Tirs et finition

| Compétence | Combo(s) spécial(aux) | Cartes | Effet |
|---|---|---|---|
| Tir en banane | Tir en banane / Roi des coups francs / Coup franc légendaire | Corners + Tirs / Coups francs + Corners + Entraînement aux pénaltys / Corners + Visualisation + Mini-camp | Permet de brosser les coups francs directs et les frappes autour des défenseurs, et parfois de tenter un corner rentrant direct. |
| Bicyclette retournée | Bicyclette retournée | Tirs + Aérobic + Judo | Permet de tenter une bicyclette retournée sur les ballons aériens devant le but. |
| Boulet de canon | Boulet de canon | Tirs + Musculation + Autographes | Garde les frappes puissantes tendues et rapides beaucoup plus longtemps au lieu qu'elles retombent vite. |
| Tir en cloche | Tir en cloche | Tirs + Aromathérapie + Mini-camp | Donne parfois aux frappes au sol à distance une trajectoire flottante et plongeante imprévisible. |
| Shoot extra long | Shoot extra long | Tirs + Coup de pied + Jeux vidéo | Permet au joueur de tirer depuis le milieu de terrain lorsque le gardien adverse est avancé. |
| Tête plongeante | Tête plongeante | Tacle glissé + Têtes + Thermes | Permet d'effectuer une tête plongeante avec une récupération plus rapide qu'une tête classique. |

À noter la distinction entre **Boulet de canon** et **Shoot extra long** : c'est **Shoot extra long** qui pousse un joueur à décider de tirer depuis le milieu de terrain, tandis que **Boulet de canon** fait planer les frappes puissantes plus loin et plus vite.

<!-- detailed -->
Conditions exactes de déclenchement des compétences de tir :

- **Tir en banane** (compétence `1`, accordée par l'un des 3 combos) :
  - *Corners* : `20 %` de chances (lorsque le tireur est orienté vers le but) d'envoyer un corner brossé directement vers la cage.
  - *Coups francs et tirs dans le jeu* : sur coup de pied arrêté, ou dans le jeu lorsqu'au moins 2 adversaires se trouvent dans l'axe du tir, remplace la courbe fixe par défaut (`8`) par une valeur tirée au hasard dans une table de 8 courbes.
- **Bicyclette retournée** (compétence `6`) : sur un ballon haut (écart de hauteur $\ge 4$) dans la zone centrale devant le but (dans la surface, face au cadre) avec suffisamment de temps (`< 20`), `20 %` de chances (`1` sur `5`) de déclencher la bicyclette retournée.
- **Boulet de canon** (compétence `7`) : sur une frappe puissante (vitesse de tir $\ge 120$), fixe le compteur de portance du ballon à `30` ticks au lieu de `10`. Tant que ce compteur est actif, chaque fois que la vitesse verticale du ballon descend sous `6`, elle est remontée à `6` et le compteur diminue de `1`.
- **Tir en cloche** (compétence `8`) : sur une frappe au sol à distance ($\ge 20$) avec assez de puissance/angle ($\ge 4$), `10 %` de chances d'activer l'effet flottant. Tous les `8` ticks en vol, le ballon suit une table irrégulière en 10 étapes qui le fait dévier latéralement et plonger, au lieu d'une courbe régulière.
- **Shoot extra long** (compétence `9`) : lorsque le joueur choisit son action balle au pied juste après la ligne médiane (zones offensives `18` à `20`), si le gardien adverse est sorti de sa ligne (dans un état avancé ou hors de la bande de but), force un tir au but.
- **Tête plongeante** (compétence `10`) : lors d'une tête dans la surface, `30 %` de chances d'utiliser l'animation de tête plongeante, qui réduit aussi le temps de récupération de `50` ticks à `10`.
<!-- /detailed -->

### Dribbles, passes et coups de pied arrêtés

| Compétence | Combo spécial | Cartes | Effet |
|---|---|---|---|
| Feinte en ciseaux | Feinte en ciseaux | Agilité + Autographes | Donne une petite chance supplémentaire d'éliminer un tacle dans le camp adverse grâce à un passement de jambes. |
| Roulette | Roulette | Agilité + Étirements + Jeux vidéo | Donne une petite chance supplémentaire d'esquiver un tacle dans le camp adverse par une roulette. |
| Passe en aveugle | Passe en aveugle | Passes + Sprint + Visualisation | Effectue parfois une passe au sol à l'aveugle dans le camp adverse. |
| Longue touche | Longue touche | Musculation + Aérobic + Thermes | Permet d'effectuer de longues touches directement dans la surface depuis le tiers offensif. |

<!-- detailed -->
Conditions exactes pour les dribbles, passes et touches :

- **Feinte en ciseaux** (compétence `2`) et **Roulette** (compétence `13`) : lorsqu'un défenseur attaque un dribbleur balle au sol dans le camp adverse (zones offensives `21` à `35`), le jeu tire un nombre de `0` à `99` contre le seuil de réussite du tacle. Si le tacle devrait normalement réussir, un tirage inférieur à `8` peut sauver le porteur du ballon :
  - Les tirages pairs (`0, 2, 4, 6`, jusqu'à `4 %`) déclenchent **Feinte en ciseaux**, qui déséquilibre le défenseur avec un bref ralenti.
  - Les tirages impairs (`1, 3, 5, 7`, jusqu'à `4 %`) déclenchent **Roulette**, qui efface le défenseur avec un bref ralenti.
  - Un joueur disposant des deux compétences profite de toute la plage `0`–`7` (jusqu'à `8 %`).
- **Passe en aveugle** (compétence `11`) : sur une passe au sol dans le camp adverse (zones `21` à `35`) à courte ou moyenne distance, `30 %` de chances d'exécuter une passe en aveugle avec un bref ralenti.
- **Longue touche** (compétence `12`) : lors d'une touche dans le tiers offensif, le jeu vérifie si un joueur sur le terrain possède cette compétence. Les joueurs qui ont **Longue touche** sont prioritaires pour la tirer et l'équipe se place pour une touche longue dans la surface ; si personne sur le terrain ne l'a, le drapeau de longue touche est retiré et une touche classique est jouée.
<!-- /detailed -->

### Gardien et rôle d'équipe

| Compétence | Combo spécial | Cartes | Effet |
|---|---|---|---|
| Gardien à l'attaque | Gardien à l'attaque | Coups francs + Course + Karaoké | **Gardiens uniquement.** Permet au gardien de monter en attaque en fin de match quand l'équipe est menée d'un but, et de conserver légèrement plus longtemps le ballon au pied. |
| Capitaine | Capitaine | Course + Réunion | Désigne le joueur comme capitaine du club (en tête de l'équipe à l'entrée sur le terrain et aux cérémonies). Un seul joueur porte ce rôle à la fois. |

<!-- detailed -->
Règles exactes pour le gardien et le capitaine :

- **Gardien à l'attaque** (compétence `14`, combo réservé aux gardiens) :
  - *Montée en fin de match* : après la 80e minute, lorsque l'équipe du gardien est menée d'exactement `1` but et a la possession, le gardien monte dans la surface adverse.
  - *Balle au pied* : relève le seuil d'adversaires proches de `2` à `3` et ralentit le compteur d'urgence, ce qui laisse le gardien garder ou conduire le ballon un peu plus longtemps avant de passer ou dégager.
- **Capitaine** (compétence `4`) : active le bit de compétence sur le joueur et remplace l'unique emplacement de capitaine désigné du club. Avant chaque match, le jeu attribue un score de leadership aux 11 titulaires et ajoute un bonus de `+1000` au capitaine désigné, ce qui lui garantit de mener l'équipe (s'il n'est pas sur le terrain, le joueur au plus haut score de leadership prend sa place).
<!-- /detailed -->

### Compétences inutilisées

Deux combos spéciaux enregistrent un bit de compétence sur le joueur qui n'est **jamais vérifié pendant un match** :

| Compétence | Combo spécial | Cartes | État |
|---|---|---|---|
| Demi-tour dribblé | Demi-tour dribblé | Agilité + Aérobic | Enregistrée sur le joueur, mais sans aucun effet en match. |
| Piège du hors-jeu | Piège du hors-jeu | Défense en ligne + Réunion | Enregistrée sur le joueur, mais sans aucun effet en match. |

Ces combos accordent malgré tout leurs gains d'aptitudes habituels et leurs variations de poids de [type](../../players/player-types/) : ils restent donc utiles pour développer un joueur.

<!-- detailed -->
**Demi-tour dribblé** (compétence `3`) est même attribuée comme compétence innée à 300 joueurs dans la base de données, tandis que **Piège du hors-jeu** (compétence `5`) n'est attribuée à aucun. Aucun de ces deux bits n'est lu par le moteur de match.
<!-- /detailed -->

## Célébrations de but

Il existe **6** célébrations de but spéciales, chacune débloquée par un combo spécial à 3 cartes :

| Célébration | Combo spécial | Cartes |
|---|---|---|
| Faire l'avion | Faire l'avion | Coups francs + Jonglage + Musculation |
| Berceuse | Berceuse | Marquage + Mini-match + Aromathérapie |
| Samba | Samba | Analyse vidéo + Tacle glissé + Agilité |
| Acrobaties | Acrobaties | Contre + Aérobic + Étirements |
| Pieds en or | Pieds en or | Pressing + Coup de pied + Réunion |
| Petit train | Petit train | Défense en ligne + Étirements + Thermes |

Les célébrations sont purement visuelles. Elles se déclenchent après un but dans les conditions normales de célébration : pas en match d'entraînement, pas lorsque l'équipe qui marque est encore menée au score, et pas lorsqu'elle mène déjà de plus de 3 buts.

<!-- detailed -->
Les célébrations de but correspondent aux compétences `17` à `22` (bits `0` à `5` de l'octet des célébrations). Quand un joueur marque dans les conditions normales de célébration :

- Si son octet de célébrations vaut `0`, l'une des `3` célébrations par défaut (`1` à `3`) est tirée au sort.
- Si au moins un bit est activé, le jeu rassemble toutes les célébrations apprises dans une liste et en choisit une de façon équiprobable (`4` à `9`).
<!-- /detailed -->
