# Comment vos joueurs se déplacent

Quand un joueur n'a pas le ballon, l'endroit où il court dépend de cinq choses : la zone privilégiée, le style de jeu, les adversaires à surveiller, le type du joueur, et ses aptitudes combinées à ce que fait l'adversaire.

<!-- detailed -->
Ces cinq couches interagissent :

1. La zone privilégiée fixe le bloc de l'équipe en hauteur et donne à chaque joueur de champ un point d'ancrage mobile.
2. Le style de jeu change la posture de l'équipe selon le score et la minute.
3. Les adversaires à surveiller prennent le pas sur le comportement habituel et attachent un défenseur à un adversaire.
4. Le type de joueur, ou plutôt les 12 poids cachés qu'il résume, choisit l'action : où aller par rapport au point d'ancrage, au ballon, aux coéquipiers et aux adversaires.
5. Les aptitudes et la situation adverse règlent la vitesse de course, l'effet de la fatigue, la limite du hors-jeu et les déclencheurs défensifs.

Les distances ci-dessous sont dans l'unité du jeu. Le terrain va de `-12288` à `+12288` en longueur et de `-8192` à `+8192` en largeur.
<!-- /detailed -->

## Zone privilégiée

Deux réglages de la tactique de l'équipe donnent sa forme à votre équipe.

- La position de la zone décide à quelle hauteur sur le terrain l'équipe joue.
- La taille de la zone décide à quel point les lignes restent proches. Une zone réduite forme un bloc compact, une zone étendue étire l'équipe.

Chaque joueur a sa place dans cette zone, et la plupart de ses courses se font autour d'elle.

<!-- detailed -->
### Le calcul du point d'ancrage

La position (ligne orange) est une valeur $P$ de `0` à `100`. Elle fixe la profondeur de base $b$ de la ligne défensive, de `-9216` à `-2048` :

$$b = \left\lfloor \frac{7168 \times P}{100} \right\rfloor - 9216$$

Les limites (lignes rouges) fixent l'échelle verticale $s$ de la zone, de `100` à `200`.

Pendant le match, le jeu met sans cesse à jour $s$ et le début $z$ de la zone active. $z$ reste toujours entre $b$ et la position prévue du ballon. La profondeur $y_f$ de chaque joueur de champ dans la formation est ensuite reportée dans la zone active pour donner son point d'ancrage $y_a$, où $d$ est le sens de l'attaque (`+1` ou `-1`) :

$$y_a = \left(z + \frac{6 \times s \times (y_f + 8192)}{800}\right) \times d$$

La défense en zone, le marquage individuel, les triangles, le démarquage, les dépassements, les courses en diagonale et les courses dans la surface sont tous calculés à partir de ce point.
<!-- /detailed -->

## Style de jeu

Vous choisissez un jeu offensif, équilibré ou défensif. Le jeu s'adapte ensuite au score, puis de nouveau à partir de la 75e minute.

| Votre choix | Avant la 75e minute | À partir de la 75e minute |
|---|---|---|
| Offensif | Attaque quand l'équipe perd, sinon joue équilibré. | Attaque en cas de défaite ou de nul, reste équilibré avec un but d'avance, défend avec deux buts ou plus. |
| Équilibré | Joue équilibré, défend avec deux buts d'avance ou plus. | Attaque en cas de défaite, reste équilibré en cas de nul, défend en cas de victoire. |
| Défensif | Joue équilibré en cas de défaite, sinon défend. | Joue équilibré en cas de défaite ou de nul, défend en cas de victoire. |

En attaque, l'équipe continue de monter même sans le ballon, et fait ses passes et ses tirs plus tôt. En défense, elle se replie bas, envoie moins de joueurs vers l'avant et dégage le ballon plus prudemment.

<!-- detailed -->
Un quatrième style, interne au jeu, attaque dans toutes les situations.

La posture en cours change quatre choses :

- **Distance de repli de la zone derrière le ballon :** `2 048` unités en attaque, `4 096` en jeu équilibré et `7 168` en défense. En jeu équilibré, la zone reprend sa taille de base sans le ballon.
- **Qui participe à l'attaque :** en défense, les joueurs sortent moins facilement de la formation pour monter.
- **Rythme :** en attaque, le délai après la réception du ballon est de `0` au lieu de `20`.
- **Passes et dégagements :** en défense, un joueur sous pression dégage ou joue la sécurité plus volontiers. En attaque, le choix de la passe favorise les solutions vers l'avant.
<!-- /detailed -->

## Adversaires à surveiller

Vous pouvez désigner jusqu'à trois adversaires à surveiller, avant le match, à la mi-temps ou lors d'un remplacement. Le défenseur attribué à l'un d'eux le suit de près, quel que soit son type. Ce défenseur a aussi peu de chances de le lâcher pour aller au pressing, et il ne le quittera pas pour couvrir un coéquipier.

<!-- detailed -->
Chaque défenseur reçoit un adversaire direct d'après les postes dans les deux formations, même si vous ne désignez personne. Un défenseur dont le poids de marquage individuel dépasse celui de défense en zone, comme un colleur, suit cet adversaire. Sinon, comme un zonier, il garde sa zone.

Quand cet adversaire est à surveiller, trois règles s'appliquent au défenseur :

1. Le marquage individuel est forcé, et les 12 poids sont ignorés.
2. Pour choisir qui va au pressing, le jeu classe les défenseurs selon leur distance au porteur du ballon. Ce défenseur reçoit une pénalité de `576` sur la distance au carré (le carré de `24` cases), sauf si l'adversaire à surveiller a le ballon.
3. Le défenseur est écarté quand l'équipe cherche quelqu'un pour couvrir un coéquipier hors de sa position.
<!-- /detailed -->

## Type de joueur

Le type résume ce qu'un joueur aime faire sans le ballon, comme presser, tenir une zone ou courir dans le dos de la défense. Voir [Types de joueur](../../players/player-types/).

## Aptitudes

- La vitesse fait courir un joueur plus vite.
- L'endurance décide combien de temps il tient. Courir le fatigue, et la fatigue ne redescend pas pendant le match. Une fois sa limite dépassée, il ralentit. Bien au-delà, il marche et s'arrête parfois pour souffler.
- L'aptitude au tir, la technique, la ténacité, la puissance de saut et la volonté ne changent pas l'endroit où un joueur court. Elles comptent avec le ballon, dans les duels et dans les têtes.

<!-- detailed -->
### Fatigue

L'endurance fixe une réserve pour le match. Chaque instant passé à courir ajoute de la fatigue, de `0` à `21 600`. S'arrêter ou marcher ne fait que suspendre la hausse.

- Dès que la fatigue dépasse la réserve, la vitesse de course et les tests d'aptitude liés à la fatigue baissent selon une courbe de 65 paliers, jusqu'à environ 55 %.
- Quand la fatigue dépasse la réserve de plus de `3 600`, les courses sans ballon se font au pas. À chaque décision, le joueur a 1 chance sur 20 de s'arrêter pour reprendre son souffle.

### Vigilance cachée

Deux valeurs cachées de `0` à `100` comptent aussi. Le jeu ne les montre pas et ne les nomme pas.

- La vigilance défensive $A_d$ règle la vitesse de réaction au pressing, la qualité du placement pour contrer les tirs et la distance à partir de laquelle le joueur presse : $2048 + 6144 \times A_d / 100$.
- La vigilance offensive $A_o$ règle la profondeur des courses dans la surface : $7168 + 3072 \times A_o / 100$.
<!-- /detailed -->

## L'adversaire

- Vos attaquants sont retenus par la ligne défensive adverse, à cause du hors-jeu. Une ligne basse leur laisse plus de place.
- Vos défenseurs réagissent aux adversaires qui entrent dans leur zone, et tentent de couper les passes qui leur sont destinées.

<!-- detailed -->
- **Hors-jeu :** le point visé par un attaquant est toujours limité par le défenseur de champ le plus reculé, ou par le ballon s'il est plus avancé. Une ligne basse laisse les buteurs et les sprinteurs aller plus loin.
- **Défense en zone :** suit tout adversaire qui entre à moins de `3 072` unités de la zone du défenseur.
- **Pressing :** prévoit la position du porteur du ballon jusqu'à 10 images à l'avance.
- **Interception :** se place à mi-chemin entre le ballon et l'adversaire le plus proche qui ne le porte pas.
- **Démarquage :** sprinte de `3 072` unités à l'opposé d'un adversaire situé à moins de `3 072` unités du point d'ancrage.
- **Contre des tirs :** calcule l'angle du ballon vers les deux poteaux, en tenant compte de la place de votre gardien.
<!-- /detailed -->

## Options de contrôle

Les options de contrôle affichées à l'écran du manager, comme le style de jeu et la discipline, ne changent rien aux matchs que vous dirigez vous-même. Selon le manuel du jeu, elles servent en match de classement, où vous ne pouvez pas donner d'ordres en direct.

<!-- detailed -->
Il y en a quatre : style de jeu, discipline, remplacements et sélection de joueurs. Chacune est une valeur de `0` à `100` qui commence à `50`. Elles sont copiées dans le profil partagé par Wi-Fi et StreetPass. L'entraînement, les transferts, les finances et les supporters ne les utilisent pas non plus. Leur poids en match de classement est `unk`.
<!-- /detailed -->
