# Événements de saison

Un **événement** est une scène que le jeu déclenche lui-même au début d'une semaine : une annonce de la secrétaire, une conférence de presse, le départ d'un joueur. Le **calendrier** fixe les semaines où ces événements peuvent avoir lieu. Il couvre toute la saison, de juin à mai, et ne dépend pas des dates de vos matchs.

Cette page présente chaque événement : quand il arrive, ce qui le déclenche et ce qu'il change pour votre club.

En bref :

- le calendrier contient **six** événements, tous présentés ci-dessous. Il n'y en a pas d'autre, et aucun événement aléatoire comme un sponsor ou un tournoi surprise ;
- ils n'apportent que trois sortes de changement : le **nouveau manager**, les **départs** de joueurs et l'**équipe All-star** ;
- un joueur que vous n'utilisez jamais peut demander à partir, même si son contrat est renouvelé.

## Le calendrier

| Quand | Événement | Effet |
|---|---|---|
| 1re semaine de juin | [Joueurs qui veulent plus de temps de jeu](#joueurs-qui-veulent-plus-de-temps-de-jeu), puis un mot sur la nouvelle saison | Des joueurs peuvent partir |
| 2e semaine de juin | [Un nouveau manager dans votre ligue](#un-nouveau-manager-dans-votre-ligue) | Un club change de manager |
| De la 1re semaine de juillet à la 4e semaine d'août | [Départs des joueurs sans contrat](#joueurs-sans-contrat) | Des joueurs peuvent partir |
| 1re semaine de janvier | Rappel de la date de clôture des transferts (4e semaine de janvier) | Aucun |
| 1re semaine de mars | Annonce de l'[équipe All-star](#all-star) | 18 joueurs sont choisis |
| 2e semaine de mars | [Match amical All-star](#all-star) | Vos joueurs choisis gagnent du temps sur leur potentiel |

<!-- detailed -->
Une saison compte 48 semaines, numérotées à partir de `0` (1re semaine de juin). Les événements ont lieu aux semaines `0`, `1`, `4` à `11`, `28`, `36` et `37`. Quand une semaine contient un événement, il se joue dès le début de la semaine, avant que vous puissiez faire quoi que ce soit.
<!-- /detailed -->

## Un nouveau manager dans votre ligue

En début de saison, la secrétaire peut annoncer qu'un club de votre ligue a un nouveau manager. Une conférence de presse suit, avec son Mii et un journal. C'est un vrai joueur : quelqu'un dont vous avez reçu l'équipe via **StreetPass** et que vous avez affronté lors d'une saison précédente. Il se souvient de votre match, et ce qu'il dit dépend du résultat :

| Votre match contre lui | Ce qu'il dit |
|---|---|
| Vous avez gagné | Il veut sa revanche |
| Vous avez fait match nul | Il espère vous départager |
| Vous avez perdu | Il admire votre esprit d'équipe |

### Comment le déclencher

1. Recevez une équipe via StreetPass.
2. Jouez un **match amical** contre elle, au stade. Un match court ne compte pas, pas plus qu'un match contre une équipe SpotPass, une équipe achetée ou un adversaire en communication sans fil locale ou en ligne.
3. Attendez. Il arrive au début de la **deuxième saison après** le match : un match amical joué pendant la saison 3 peut l'amener en saison 5.

Le résultat n'a pas d'importance : une victoire, un nul et une défaite donnent la même chance.

Certaines conditions peuvent l'empêcher :

- un club ne peut changer de manager que s'il est dans **votre ligue**, s'il a fait une **mauvaise saison précédente** et s'il garde le même manager depuis au moins trois saisons. La première conférence de presse est donc possible en **saison 3** ;
- son nom doit être différent du vôtre et de celui de chaque manager déjà arrivé de cette façon ;
- le jeu retient **10 managers** au maximum. Quand la liste est pleine, les nouveaux adversaires ne sont pas ajoutés ;
- il n'y a qu'**un seul** nouveau manager par saison. Si plusieurs sont prêts, l'un d'eux est tiré au sort et **les autres sont oubliés**. Un manager prêt alors qu'aucun club n'est disponible est oublié lui aussi.

Pour en voir plusieurs, répartissez vos matchs amicaux StreetPass sur plusieurs saisons. Un manager oublié peut revenir : il suffit de jouer un nouveau match amical contre lui.

<!-- detailed -->
### Délai exact

Chaque manager retenu possède un compteur de saisons. Il commence à 0 et augmente de 1 à chaque 2e semaine de juin. Le manager est prêt quand il atteint 2. Un match amical joué la 1re semaine de juin tombe juste avant ce décompte : l'attente est alors plus courte d'une saison.

| Match amical joué | Il est prêt |
|---|---|
| Saison $N$, 1re semaine de juin | Saison $N+1$ |
| Saison $N$, n'importe quelle semaine suivante | Saison $N+2$ |

Rejouer contre un manager déjà dans la liste ne change rien : ni le score dont il se souvient, ni son compteur.

### Quel club il rejoint

Un club est candidat s'il remplit ces trois conditions :

- il est dans votre ligue actuelle ;
- la saison précédente, il a fini dans la seconde moitié de cette ligue : 4e ou moins bien en Ligue Débutants et en Ligue Espoirs, 5e ou moins bien en Ligue Pro2, 7e ou moins bien en Ligue Pro1. Un club qui vient d'arriver d'une autre ligue remplit toujours cette condition ;
- son dernier changement de manager remonte à au moins 3 saisons. Tous les clubs commencent à 0 dans une nouvelle partie, et le compte augmente juste avant la vérification.

Le candidat qui a la note la plus élevée obtient le manager :

$$3 \times P + 2 \times Y$$

$P$ est son rang de la saison précédente, compté à partir de 0 pour le champion (la moitié de la taille de la ligue pour un club qui vient d'arriver). $Y$ est le nombre de saisons depuis son dernier changement de manager, 99 au maximum.

### Autres limites

Le Mii du manager doit être valide. Une dernière condition, sur les données de l'équipe StreetPass, est `unk`.
<!-- /detailed -->

### Ce que cela change

Le Mii du nouveau manager apparaît sur l'écran d'informations du club. C'est tout : le club garde son nom, ses joueurs, sa formation et sa place dans la ligue. Il ne devient ni plus fort ni plus faible, et ne récupère pas les joueurs de l'équipe StreetPass.

## Les joueurs qui partent

### Joueurs qui veulent plus de temps de jeu

La 1re semaine de juin, un joueur peut partir parce qu'il a trop peu joué la saison précédente. **Renouveler son contrat ne le protège pas.** Le risque dépend de sa part des matchs officiels du club, sans compter ceux qu'il a manqués parce qu'il était indisponible :

| Matchs joués la saison précédente | Risque de départ |
|---|---:|
| Aucun | 36 % |
| 5 % | 13 % |
| 10 % | 7 % |
| 15 % | 4 % |
| 20 % | 2 % |
| 29 % ou plus | 0 % |

Seuls les joueurs qui ont déjà passé deux saisons chez vous sont concernés, en comptant celle de leur arrivée. Une recrue récente peut rester sur le banc sans risque.

**Pour garder un remplaçant, donnez-lui environ un match officiel sur trois.** Même un ou deux matchs dans la saison réduisent beaucoup le risque.

<!-- detailed -->
La part vaut $\lfloor 100 \times \text{matchs joués} / \text{matchs où il était disponible} \rfloor$. Un joueur sans aucun match disponible dans la saison n'est pas testé. Le tirage est séparé pour chaque joueur.

| Part | Risque | Part | Risque | Part | Risque |
|---:|---:|---:|---:|---:|---:|
| 0 | 36 % | 7 | 10 % | 14 à 16 | 4 % |
| 1 | 28 % | 8 | 9 % | 17 à 18 | 3 % |
| 2 | 22 % | 9 | 8 % | 19 à 22 | 2 % |
| 3 | 18 % | 10 | 7 % | 23 à 28 | 1 % |
| 4 | 16 % | 11 à 12 | 6 % | 29 et plus | 0 % |
| 5 | 13 % | 13 | 5 % | | |
| 6 | 12 % | | | | |

Le compteur de saisons d'un joueur commence à 1 quand il arrive en cours de saison, ou à 0 quand il signe après le dernier match officiel. Il augmente de 1 au début de chaque saison, et le joueur est testé à partir de 3.
<!-- /detailed -->

### Joueurs sans contrat

Tous les contrats expirent après votre dernier match officiel de la saison. Le jeu vous laisse jusqu'à la fin du mois de juin pour les renouveler. À partir de la 1re semaine de juillet, chaque joueur sans nouveau contrat peut partir, et le risque augmente de semaine en semaine :

| Semaine | Risque cette semaine | Risque total depuis juillet |
|---|---:|---:|
| Juillet, 1re semaine | 20 % | 20 % |
| Juillet, 2e semaine | 20 % | 36 % |
| Juillet, 3e semaine | 30 % | 55 % |
| Juillet, 4e semaine | 30 % | 69 % |
| Août, 1re semaine | 40 % | 81 % |
| Août, 2e semaine | 50 % | 91 % |
| Août, 3e semaine | 70 % | 97 % |
| Août, 4e semaine | 100 % | 100 % |

Fin août, il ne reste aucun joueur sans contrat.

### Où ils vont

Dans les deux cas, le joueur rejoint un autre club, reste sans club ou **met un terme à sa carrière**. Il arrête si son horloge du potentiel a atteint environ **6 saisons**. Une [convocation All-star](../all-star/) fait reculer cette horloge : elle retarde donc aussi ce moment.

<!-- detailed -->
La limite est de 288 semaines sur l'horloge du potentiel, qui va de 0 à 384. Les blessures la font avancer.
<!-- /detailed -->

## All Star

La 1re semaine de mars, le jeu choisit **18 joueurs** pour l'équipe All-star, surtout d'après leurs résultats de la saison. Les vôtres peuvent en faire partie si votre club est en **Ligue Pro1** ou en **Ligue Pro2**. L'équipe joue un match amical la semaine suivante.

Une convocation fait revenir votre joueur d'une demi-saison à une saison en arrière sur sa courbe de potentiel : son déclin arrive plus tard. Le jeu peut aussi vous proposer d'entraîner l'équipe.

Pour savoir comment les joueurs sont choisis et comment y placer les vôtres, voir la page [All Star](../all-star/).

## La fin de la saison

Ces annonces n'ont pas de date fixe. Elles arrivent après votre **dernier match officiel** de la saison :

- le statut du club progresse ou régresse, et le budget suit ;
- les récompenses des trophées sont ajoutées au prochain budget ;
- les contrats des joueurs expirent.

La fin de chacune de vos **trois premières saisons** ajoute aussi de nouvelles équipes à la liste des adversaires à acheter, au stade : deux équipes d'entraînement et une équipe de défi à chaque fois. Ces équipes étaient vendues sur le Nintendo eShop.

Un dernier message clôt la saison la 4e semaine de mai.

## Les annonces qui dépendent de vos joueurs

Au début de n'importe quelle semaine, le jeu peut aussi vous annoncer :

- qu'un joueur s'est blessé à l'entraînement ;
- qu'un joueur est de retour de blessure ;
- qu'un joueur à qui vous avez fait une offre a donné sa réponse.

Elles découlent de vos choix et de la fatigue de vos joueurs. Elles ne font pas partie du calendrier.
