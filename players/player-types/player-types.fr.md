# Types de joueur

Chaque joueur possède l'un des 12 types, affiché sur sa fiche et dans la liste de l'effectif. Le type résume la façon dont un joueur se comporte sans le ballon : s'il penche plutôt vers la défense ou vers l'attaque, et de quelle manière.

Il ne change pas ses aptitudes et n'a aucune influence sur ce qu'il fait quand il a le ballon.

<!-- detailed -->
Derrière le type se trouvent 12 poids cachés, 5 défensifs et 7 offensifs. Le type n'en est qu'un résumé, sur une carte à deux axes. Pendant un match, le jeu ne regarde pas le type : ce sont les poids qui font bouger les joueurs de champ quand ils n'ont pas le ballon.
<!-- /detailed -->

## Les 12 types

| Type | Catégorie | Ce que le joueur a tendance à faire |
|---|---|---|
| Équilibré | Centre / neutre | Un peu de tout, selon son poste dans la formation. |
| Dynamique | Hybride / d'une surface à l'autre | Parcourt le terrain et passe vite de l'attaque à la défense. |
| Travailleur | Hybride (marquage individuel) | Marque un adversaire de près et soutient quand même l'attaque. |
| Autonome | Hybride (zone) | Protège une zone et jaillit vers l'avant pour marquer. |
| Capteur | Défensif (pressing et contre) | Met la pression sur les adversaires et s'interpose sur les tirs. |
| Soutien | Défensif (couverture de zone) | Tient une zone et couvre ses coéquipiers. |
| Colleur | Défensif (marquage individuel) | Reste collé à un adversaire et tente d'intercepter. |
| Zonier | Défensif (balayage de zone) | Garde une zone et stoppe le danger tôt. |
| Meneur | Offensif / meneur de jeu | Trouve l'espace pour recevoir le ballon et fait tourner le jeu. |
| Sprinteur | Offensif (courses directes) | Fonce vers l'avant à toute vitesse. |
| Stratège | Offensif (soutien et liaison) | Offre des solutions de passe et crée des occasions. |
| Buteur | Offensif (finisseur) | Échappe à son marqueur et cherche le but. |

<!-- detailed -->
Quand le type d'un joueur est masqué sur un écran, par exemple parce qu'il n'a pas été observé, le jeu utilise la valeur spéciale `13` au lieu d'un type de `0` à `11`.

## Les 12 poids cachés

Chaque poids va de `0` à `100`. Le jeu ne les nomme pas : les noms ci-dessous sont des descriptions.

| N° | Poids | Côté |
|---:|---|---|
| 0 | Défense en zone | Défense |
| 1 | Marquage individuel | Défense |
| 2 | Pressing | Défense |
| 3 | Contre des tirs et couverture du but | Défense |
| 4 | Interception des passes | Défense |
| 5 | Solution de passe courte | Attaque |
| 6 | Formation d'un triangle | Attaque |
| 7 | Démarquage | Attaque |
| 8 | Dépassement du porteur du ballon | Attaque |
| 9 | Course en diagonale pour attirer les défenseurs | Attaque |
| 10 | Appel en profondeur, à la limite du hors-jeu | Attaque |
| 11 | Course dans la surface | Attaque |

Deux valeurs de vigilance, de `0` à `100` elles aussi, les accompagnent :

- La vigilance défensive : vitesse de réaction au pressing, distance à partir de laquelle le joueur presse, et qualité du placement pour contrer les tirs.
- La vigilance offensive : profondeur des courses dans la surface.
<!-- /detailed -->

## La carte des types

| | En haut : près des joueurs | En bas : dans l'espace |
|---|---|---|
| À gauche : en défense | suit et marque un adversaire | garde une zone |
| À droite : en attaque | reste près de ses coéquipiers et offre des passes | court là où il n'y a personne, vers le but |

C'est pourquoi le travailleur et l'autonome sont tous les deux au milieu de gauche à droite (ils défendent et attaquent à peu près autant), mais aux deux extrémités. Un travailleur marque un adversaire, puis offre une solution de passe à ses coéquipiers. Un autonome garde une zone, puis file seul vers le but.

```typemap
0 Équilibré
1 Dynamique
2 Travailleur
3 Autonome
4 Capteur
5 Soutien
6 Colleur
7 Zonier
8 Meneur
9 Sprinteur
A Stratège
B Buteur

Y=  0:   6 6 6 6 6 2 2 2 2 2 2 2 2 2 A A A A A A A
Y=  5:   6 6 6 6 6 6 2 2 2 2 2 2 2 2 A A A A A A A
Y= 10:   6 6 6 6 6 6 2 2 2 2 2 2 2 A A A A A A A A
Y= 15:   6 6 6 6 6 6 2 2 2 2 2 1 1 1 1 A A A A A A
Y= 20:   6 6 6 6 6 6 2 2 2 2 1 1 1 1 1 1 A A A A A
Y= 25:   6 6 4 4 4 4 4 2 2 2 1 1 1 1 1 1 A A A A A
Y= 30:   4 4 4 4 4 4 4 2 2 1 1 1 1 1 1 1 1 A A A A
Y= 35:   4 4 4 4 4 4 4 0 0 1 1 1 1 1 1 1 9 9 9 9 A
Y= 40:   4 4 4 4 4 4 0 0 0 0 1 1 1 1 1 9 9 9 9 9 9
Y= 45:   4 4 4 4 4 4 0 0 0 0 0 0 1 1 9 9 9 9 9 9 9
Y= 50:   4 4 4 4 4 4 0 0 0 0 0 0 0 0 9 9 9 9 9 9 9
Y= 55:   4 7 7 7 7 7 0 0 0 0 0 0 0 0 0 9 9 9 9 9 9
Y= 60:   7 7 5 5 5 5 5 0 0 0 0 0 0 8 8 8 8 9 9 9 9
Y= 65:   7 7 5 5 5 5 5 5 0 0 0 0 8 8 8 8 8 8 9 B B
Y= 70:   7 7 5 5 5 5 5 5 5 3 3 0 8 8 8 8 8 8 B B B
Y= 75:   7 7 7 5 5 5 5 5 5 3 3 3 8 8 8 8 8 8 B B B
Y= 80:   7 7 7 5 5 5 5 5 5 3 3 3 8 8 8 8 8 8 B B B
Y= 85:   7 7 7 7 5 5 5 5 3 3 3 3 3 8 8 8 8 B B B B
Y= 90:   7 7 7 7 5 5 5 3 3 3 3 3 3 3 8 8 B B B B B
Y= 95:   7 7 7 7 7 3 3 3 3 3 3 3 3 3 B B B B B B B
Y=100:   7 7 7 7 7 3 3 3 3 3 3 3 3 B B B B B B B B
```

<!-- detailed -->
### Comment un joueur est placé sur la carte

La carte complète compte 101 × 101 cases ; celle ci-dessus montre un point sur cinq. Le jeu transforme les 12 poids en un point $(X, Y)$, chacun de `0` à `100`, et lit le type qui s'y trouve.

- $X$ va de la défense (`0`) à l'attaque (`100`).
- $Y$ va, pour un joueur défensif, du marquage et du pressing (`0`) à la zone et à la couverture (`100`). Pour un joueur offensif, il va du soutien par les passes (`0`) à la recherche du but (`100`).

Chaque poids $w_i$ compte selon cette matrice, dont les coefficients sont notés $m_{i,c}$ pour la colonne $c$ :

| N° | Poids | Colonne 0 (X : défense ou attaque) | Colonne 1 (Y : style offensif) | Colonne 2 (Y : style défensif) | Colonne 3 (Y : style général) |
|---:|---|---:|---:|---:|---:|
| 0 | Défense en zone | `-1` | `0` | `+4` | `0` |
| 1 | Marquage individuel | `-1` | `0` | `-3` | `0` |
| 2 | Pressing | `-1` | `0` | `-1` | `-1` |
| 3 | Contre des tirs / couverture | `-1` | `0` | `+1` | `+1` |
| 4 | Interception des passes | `-1` | `0` | `+1` | `-1` |
| 5 | Solution de passe | `+1` | `-2` | `0` | `0` |
| 6 | Jeu en triangle | `+1` | `-3` | `0` | `0` |
| 7 | Démarquage | `+1` | `+2` | `0` | `0` |
| 8 | Dépassement du porteur | `+1` | `0` | `0` | `-2` |
| 9 | Course en diagonale | `+1` | `0` | `0` | `+1` |
| 10 | Appel en profondeur | `+1` | `+2` | `0` | `0` |
| 11 | Course dans la surface | `+1` | `+3` | `0` | `0` |

Pour une colonne $c$ et une échelle $S$ :

- $P$ est la somme des $w_i \cdot m_{i,c}$ pour les coefficients positifs, et $W_P$ le total de ces coefficients.
- $N$ est la somme des $w_i \cdot |m_{i,c}|$ pour les coefficients négatifs, et $W_N$ le total de leurs valeurs absolues.

$$\text{axe}(c, S) = \text{clamp}_{[-50, 50]}\!\left(\left\lfloor \frac{P \cdot S}{100 \cdot W_P} \right\rfloor - \left\lfloor \frac{N \cdot S}{100 \cdot W_N} \right\rfloor\right)$$

Les coordonnées sont ensuite :

$$\Delta X = \text{axe}(0, 240), \qquad X = \Delta X + 50$$
$$\Delta Y = \text{axe}\!\left(1, \max(0, \Delta X + 30)\right) + \text{axe}\!\left(2, \max(0, 30 - \Delta X)\right) + \text{axe}(3, 50)$$
$$Y = \text{clamp}_{[0, 100]}(\Delta Y + 50)$$

### Taille de chaque zone

| ID | Type | Plage X | Plage Y | Cases (sur 10 201) |
|---:|---|---:|---:|---:|
| 0 | Équilibré | 28–70 | 30–71 | 1 017 |
| 1 | Dynamique | 45–81 | 12–46 | 939 |
| 2 | Travailleur | 21–69 | 0–33 | 878 |
| 3 | Autonome | 22–67 | 67–100 | 865 |
| 4 | Capteur | 0–32 | 22–56 | 900 |
| 5 | Soutien | 8–41 | 57–92 | 895 |
| 6 | Colleur | 0–29 | 0–26 | 672 |
| 7 | Zonier | 0–28 | 53–100 | 734 |
| 8 | Meneur | 57–88 | 57–90 | 866 |
| 9 | Sprinteur | 70–100 | 30–67 | 827 |
| 10 | Stratège | 65–100 | 0–36 | 898 |
| 11 | Buteur | 65–100 | 64–100 | 710 |
<!-- /detailed -->

## Changer le type d'un joueur

- Seules les séances d'entraînement avec des cartes changent le type. Les matchs, les matchs courts et l'entraînement automatique quotidien ne le changent pas.
- Chaque carte pousse un peu le joueur dans une direction. Une séance utilise une, deux ou trois cartes différentes.
- Certaines associations de cartes forment un combo spécial. L'effet du combo remplace alors les effets des cartes prises séparément.

<!-- detailed -->
### L'effet d'une séance sur les poids

- Si les cartes forment un combo spécial, seules les valeurs du combo sont appliquées. Sinon, les valeurs des cartes sont additionnées, dans la limite de `[-30, +30]` par poids et par séance.
- Contrairement aux aptitudes, les poids et les vigilances ne dépendent pas du potentiel du joueur : les valeurs sont ajoutées telles quelles.
- Un poids peut être stocké jusqu'à `255`, mais il compte pour `100` au plus dans le calcul du type et en match. Les vigilances restent entre `0` et `100`.
- Le type est recalculé juste après la séance.
- Les matchs complets et les matchs courts changent les statistiques de match, la fatigue, les blessures et la familiarité avec un poste, mais jamais les poids, les vigilances ni le type. L'entraînement automatique quotidien, pour les joueurs sans séance ou blessés, ne change que les aptitudes, de façon réduite.

### Les 32 cartes

Les valeurs défensives suivent l'ordre des poids 0 à 4, les valeurs offensives celui des poids 5 à 11. La vigilance est notée `[défensive, offensive]`. La dernière colonne est la direction principale sur la carte des types.

| ID | Carte | Défense | Attaque | Vigilance | Direction |
|---:|---|---|---|---|---|
| 0 | Analyse vidéo | `[0, 0, -2, +2, -2]` | `[-2, +2, +2, 0, 0, +2, -2]` | `[0, 0]` | ↘ Attaque / surface |
| 1 | Marquage | `[-4, +5, 0, -2, +4]` | `[+1, -2, 0, -2, 0, 0, 0]` | `[+2, 0]` | ↖ Défense / marquage |
| 2 | Pressing | `[+2, 0, +6, -2, -2]` | `[-2, 0, 0, 0, 0, -2, 0]` | `[+2, 0]` | ↖ Défense / pressing |
| 3 | Contre | `[-1, -1, -4, 0, +3]` | `[-2, -2, -2, +4, +3, 0, +2]` | `[0, +1]` | ↘ Attaque / jeu direct |
| 4 | Mini-match | `[0, 0, 0, 0, -1]` | `[+4, +2, 0, 0, -3, 0, -2]` | `[+1, +1]` | ↗ Attaque / soutien |
| 5 | Défense en ligne | `[+5, -4, 0, 0, 0]` | `[+1, 0, -2, 0, 0, 0, 0]` | `[+2, 0]` | ↙ Défense / zone |
| 6 | Coups francs | `[-2, 0, 0, +2, -2]` | `[0, 0, +2, -2, 0, 0, +2]` | `[0, +1]` | ↘ Attaque / surface |
| 7 | Dribble | `[0, 0, 0, 0, 0]` | `[-2, 0, 0, +2, 0, 0, 0]` | `[0, +2]` | Neutre (dépassement) |
| 8 | Corners | `[0, 0, -2, 0, 0]` | `[0, 0, 0, 0, 0, 0, +2]` | `[0, +1]` | ↘ Attaque / surface |
| 9 | Tirs | `[0, 0, 0, 0, -2]` | `[0, 0, +2, 0, -2, 0, +2]` | `[0, +2]` | ↘ Attaque / surface |
| 10 | Passes | `[0, 0, 0, 0, 0]` | `[0, 0, 0, -2, 0, +2, 0]` | `[0, +2]` | ↓ Appel en profondeur |
| 11 | Jonglage | `[0, 0, 0, 0, 0]` | `[+2, 0, 0, 0, 0, 0, -2]` | `[+1, +1]` | ↑ Soutien |
| 12 | Tacle glissé | `[+2, -2, 0, 0, +2]` | `[0, 0, -2, 0, 0, 0, 0]` | `[+2, 0]` | ↙ Défense / zone |
| 13 | Têtes | `[0, 0, 0, 0, 0]` | `[0, 0, 0, 0, 0, -2, +2]` | `[+2, 0]` | Neutre (surface) |
| 14 | Course | `[-2, 0, 0, 0, 0]` | `[0, 0, 0, +2, +2, 0, -2]` | `[+1, +1]` | ↗ Attaque / courses |
| 15 | Musculation | `[0, +2, +2, -2, 0]` | `[0, 0, -2, 0, 0, 0, 0]` | `[+1, +1]` | ↖ Défense / marquage |
| 16 | Coup de pied | `[0, 0, 0, +2, 0]` | `[-2, 0, 0, 0, 0, 0, 0]` | `[+1, +1]` | ↙ Défense / couverture |
| 17 | Sprint | `[0, 0, 0, 0, 0]` | `[0, -2, 0, 0, +2, 0, 0]` | `[+1, +1]` | ↓ Leurre / jeu direct |
| 18 | Agilité | `[0, 0, 0, 0, 0]` | `[0, +2, 0, 0, -2, 0, 0]` | `[+1, +1]` | ↑ Jeu en triangle |
| 19 | Aérobic | `[0, 0, 0, 0, 0]` | `[+2, 0, 0, 0, 0, 0, -2]` | `[+1, +1]` | ↑ Soutien |
| 20 | Étirements | `[0, 0, 0, 0, 0]` | `[0, 0, +2, -2, 0, 0, 0]` | `[+1, +1]` | ↓ Démarquage |
| 21 | Aromathérapie | `[+2, 0, +2, 0, -2]` | `[0, 0, 0, 0, -2, 0, 0]` | `[0, 0]` | ↖ Défense / pressing |
| 22 | Méditation | `[0, 0, 0, +2, 0]` | `[0, 0, -2, 0, 0, 0, 0]` | `[0, 0]` | ↙ Défense / couverture |
| 23 | Autographes | `[-2, 0, -2, 0, 0]` | `[-2, 0, +2, +2, 0, 0, +2]` | `[0, 0]` | ↘ Attaque / finisseur |
| 24 | Entraînement aux pénaltys | `[0, 0, 0, -2, 0]` | `[0, 0, 0, 0, +2, 0, 0]` | `[0, 0]` | → Attaque |
| 25 | Judo | `[0, 0, -2, 0, +2]` | `[0, 0, +2, 0, 0, 0, -2]` | `[0, 0]` | Neutre |
| 26 | Visualisation | `[0, 0, 0, -2, -2]` | `[-2, 0, 0, +2, +2, +2, 0]` | `[0, 0]` | → Attaque |
| 27 | Réunion | `[-2, +2, 0, 0, 0]` | `[+4, 0, -2, 0, 0, -2, 0]` | `[+1, 0]` | ↑ Soutien / marquage |
| 28 | Thermes | `[0, +2, +2, 0, 0]` | `[0, -2, 0, -2, 0, 0, 0]` | `[0, 0]` | ← Défense |
| 29 | Mini-camp | `[0, -2, 0, +2, 0]` | `[-2, 0, 0, 0, 0, +2, 0]` | `[0, 0]` | ↓ Zone / profondeur |
| 30 | Jeux vidéo | `[0, 0, 0, 0, +2]` | `[+2, 0, 0, 0, -2, 0, -2]` | `[0, 0]` | ↖ Défense / soutien |
| 31 | Karaoké | `[+2, -2, 0, 0, 0]` | `[0, +2, 0, -2, 0, -2, +2]` | `[0, 0]` | ↓ Zone / surface |

### Les combos spéciaux qui déplacent le plus le type

Voici les combos pour joueurs de champ qui donnent le plus grand déplacement $(\Delta X, \Delta Y)$ en une séance, à partir d'un joueur dont tous les poids valent `50`.

| Direction / types visés | Combo | Cartes nécessaires | `(ΔX, ΔY)` |
|---|---|---|---:|
| ← Défense / Capteur | Défense d'acier | Marquage + Pressing | `(-9, -2)` |
| ↖ Colleur / Travailleur | Relais de marquage | Marquage + Jeux vidéo | `(-5, -4)` |
| ↖ Colleur / Capteur | Méga-pressing | Pressing + Musculation + Mini-camp | `(-6, -3)` |
| ↖ Travailleur / Colleur | Milieu impitoyable | Pressing + Dribble + Tacle glissé | `(-3, -5)` |
| ↖ Travailleur / Colleur | Marquage à la culotte | Marquage + Course | `(-3, -4)` |
| ↙ Zonier / Soutien / Autonome | Blocage | Tacle glissé + Étirements | `(-5, +4)` |
| ↙ Zonier / Soutien | Cadenassage | Analyse vidéo + Marquage + Défense en ligne | `(-3, +4)` |
| ↙ Soutien / Capteur | Mur infranchissable | Coup de pied + Méditation | `(-5, +2)` |
| → Attaque / Sprinteur | Buteur vedette | Corners + Aérobic + Autographes | `(+8, 0)` |
| → Attaque / Sprinteur | Renard des surfaces | Aromathérapie + Méditation + Visualisation | `(+5, 0)` |
| ↘ Buteur / Meneur | Bonne étoile | Contre + Autographes + Entraînement aux pénaltys | `(+6, +2)` |
| ↘ Buteur / Meneur | Tir puissant | Contre + Tirs + Sprint | `(+5, +3)` |
| ↘ Meneur / Buteur | Course en diagonale | Course + Visualisation | `(+3, +3)` |
| ↗ Dynamique / Stratège | Dédoublement | Contre + Course | `(+3, -2)` |
| ↗ Stratège / Dynamique | Amour de l'équipe | Aromathérapie + Autographes + Réunion | `(+3, -1)` |
<!-- /detailed -->

## Quel entraînement viser

Choisissez le type actuel de votre joueur. Pour chacun des autres types, le tableau indique le combo ou la carte à répéter.

```training
training.json
```

- Répétez l'entraînement et arrêtez dès que le joueur a le type voulu. Continuer peut le pousser dans une autre zone.
- « Séances » est un nombre typique. Il varie beaucoup d'un joueur à l'autre, car deux joueurs de même type ne sont pas au même endroit sur la carte.
- « Réussite » indique à quelle fréquence cela a fonctionné, en 12 séances au plus par étape, sur les 1 125 joueurs adverses présents dans le jeu. Vos joueurs peuvent réagir autrement.
- L'entraînement modifie aussi les aptitudes du joueur. Ce tableau ne s'intéresse qu'au type.

<!-- detailed -->
Le tableau est calculé avec les valeurs des cartes et la carte ci-dessus : chaque option est appliquée de façon répétée à tous les joueurs adverses du type de départ, pendant 12 séances au plus. Quand aucune option seule n'atteint 70 %, un passage par un type intermédiaire est essayé.

## Ce que font les poids en match

Avec le ballon, les actions d'un joueur de champ dépendent de ses aptitudes, de son pied fort et de ses compétences spéciales. Sans le ballon, chaque nouvelle action est l'un des 12 comportements, choisi d'après les 12 poids.

### Comment une action est choisie

La plupart des choix sont un tirage au sort. Le jeu prend le plus petit poids non nul $w_{\min}$ parmi les comportements disponibles, puis remplace chaque poids non nul :

$$w'_i = w_i - w_{\min} + 20$$

La chance de chaque comportement est proportionnelle à $w'_i$. Grâce au `+20`, un comportement secondaire peut toujours sortir, mais les poids très entraînés sortent beaucoup plus souvent.

**En défense**, l'équipe donne d'abord à chaque défenseur les rôles qu'il peut prendre : pressing obligatoire, pressing facultatif, contre des tirs ou couverture, interception.

- Avec le pressing obligatoire, le joueur presse aussitôt.
- Si l'adversaire qu'il marque est signalé comme une menace, il le marque aussitôt.
- Sans rôle, il choisit toujours la défense en zone, ou le marquage individuel si ce poids est strictement plus élevé.
- Avec un ou plusieurs rôles, il tire au sort entre le plus élevé des poids de défense en zone et de marquage individuel (la zone en cas d'égalité) et les comportements que ses rôles permettent : pressing, contre des tirs, interception.

**En attaque**, un joueur sans rôle de soutien actif trottine pour garder sa place dans la formation. Les autres tirent au sort un comportement offensif, avec deux limites :

- À plus de `6 144` unités du ballon (une distance au carré supérieure à `576` cases), ils ne peuvent ni offrir une passe courte ni former un triangle.
- À plus de `1 024` unités derrière le ballon, ils ne peuvent ni se démarquer, ni faire une course en diagonale, ni partir en profondeur.

### Les 12 comportements en détail

Les distances sont dans l'unité du jeu. Le terrain va de `-8192` à `+8192` en largeur ($x$) et de `-12288` à `+12288` en longueur ($y$). Le point d'ancrage est la place du joueur dans la zone active (voir [Comment vos joueurs se déplacent](../../match/movement-and-tactics/)).

Comportements défensifs :

- **Défense en zone :** se resserre vers le centre à mesure que la formation recule. Suit l'adversaire le plus proche du point d'ancrage s'il en est à moins de `3 072` unités, sinon garde la forme de la zone.
- **Marquage individuel :** se resserre de la même façon, mais suit l'adversaire attribué quelle que soit la distance. Sans adversaire attribué, prend le plus proche à moins de `3 072` unités.
- **Pressing :** vise le porteur du ballon, en prévoyant sa position jusqu'à 10 images à l'avance. Une vigilance défensive $A_d$ élevée réduit l'hésitation, améliore l'approche côté but et augmente la portée, qui vaut $2048 + 6144 \times A_d / 100$. L'intervention commence à moins de `2 120` unités, et le joueur s'approche à `328` unités pour récupérer le ballon.
- **Contre des tirs et couverture du but :** s'il est devant le ballon, sprinte vers son but. Quand le ballon est dans le couloir central ($|x| \le 5120$), calcule l'angle vers les deux poteaux, regarde où se trouve le gardien et se place du côté découvert, plus précisément avec une vigilance défensive élevée. À moins de `30` unités de la ligne de tir, fait écran avec son corps.
- **Interception des passes :** choisit l'adversaire le plus proche autre que le porteur, se place à mi-chemin entre lui et le ballon, légèrement côté but, puis sprinte de `1 536` unités vers l'avant pour couper la passe.

Comportements offensifs :

- **Solution de passe courte :** se place à `2 560` unités du ballon, à mi-chemin entre sa direction actuelle depuis le ballon et une diagonale à 45° vers le but adverse.
- **Formation d'un triangle :** repère les deux coéquipiers les plus proches du point d'ancrage et se place à `3 072` unités, à environ 60° de la ligne qui les relie.
- **Démarquage :** si l'adversaire le plus proche du point d'ancrage est à moins de `3 072` unités, sprinte de `3 072` unités à l'opposé, sans sortir du terrain.
- **Dépassement du porteur du ballon :** garde sa largeur et sprinte jusqu'à `2 048` unités devant le ballon, dans la limite du hors-jeu.
- **Course en diagonale :** près de la ligne de hors-jeu, revient de `3 072` unités. Plus bas, sprinte de `3 072` unités vers l'avant et de `3 072` sur le côté. Cela attire les défenseurs hors de leur position.
- **Appel en profondeur :** si un couloir de passe est ouvert devant lui, demande le ballon et s'y engouffre. Sinon, attend à la limite du hors-jeu.
- **Course dans la surface :** repique vers l'axe en divisant par deux sa distance au centre ($x / 2$), et va jusqu'à une profondeur de $7168 + 3072 \times A_o / 100$, où $A_o$ est la vigilance offensive. C'est `10 240` au plus, la ligne de but étant à `12 288`.

### Principaux comportements de chaque type

| Type | Place sur la carte | Principaux comportements |
|---|---|---|
| Équilibré | Centre | Un mélange régulier de défense et d'attaque. Aucun comportement ne ressort, et le joueur s'adapte au rôle donné par la formation. |
| Dynamique | Centre droit, plutôt haut | Un peu plus tourné vers l'attaque : dépassements, passes courtes et triangles avec le ballon ; pressing et marquage individuel sans le ballon. |
| Travailleur | Centre, tout en haut | Autant de défense que d'attaque : beaucoup de marquage individuel et de pressing, puis passes courtes, triangles et dépassements vers l'avant. |
| Autonome | Centre, tout en bas | Autant de défense que d'attaque : défense en zone et couverture, puis courses dans la surface, appels en profondeur et démarquage. |
| Capteur | Extrême gauche, milieu | Très défensif : pressing, contre des tirs et interception, avec une légère préférence pour le marquage individuel sur la défense en zone. |
| Soutien | Gauche, plutôt bas | Défense en zone et couverture, avec un peu d'interception. Reste discipliné et bouche les trous derrière ses coéquipiers. |
| Colleur | Extrême gauche, haut | Marquage individuel, pressing et interception. Le marquage individuel l'emporte sur la défense en zone. |
| Zonier | Extrême gauche, bas | Défense en zone, couverture et interception. La défense en zone est au moins égale au marquage individuel. |
| Meneur | À droite du centre, plutôt bas | Démarquage, courses en diagonale et appels en profondeur, avec un peu de défense en zone et de couverture. |
| Sprinteur | Extrême droite, milieu | Dépassements et courses en diagonale, qui étirent la défense. |
| Stratège | Extrême droite, haut | Passes courtes, triangles et dépassements. Offre sans cesse des angles de passe. |
| Buteur | Extrême droite, bas | Courses dans la surface, appels en profondeur et démarquage, plus des courses en diagonale. Joue à la limite du hors-jeu. |
<!-- /detailed -->

## Gardiens de but

Le type d'un gardien de but ne compte que si vous le faites jouer comme joueur de champ.

<!-- detailed -->
Dans les buts, il suit son propre comportement, qui n'utilise ni les 12 poids ni le type.
<!-- /detailed -->
