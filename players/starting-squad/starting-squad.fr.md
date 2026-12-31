# Équipe de départ

Au début d'une partie, vous recevez 15 joueurs. Cette page explique comment ils sont choisis, dans quelle formation ils commencent et combien d'argent il vous reste. **Le choix du pays n'a aucune influence sur les joueurs que vous recevez.**

En bref :

- les 15 joueurs sont **tirés au hasard**, mais toujours avec le même nombre de joueurs à chaque poste et presque la même valeur totale ;
- la formation de départ est toujours le **4-4-2 À plat** ;
- il vous reste toujours au moins **1 000** dans votre budget pour recruter d'autres joueurs ;
- les aptitudes, le potentiel et la valeur d'un joueur sont **fixes** : un même joueur est toujours identique au départ.

## Comment les 15 joueurs sont tirés

Le nombre de joueurs par poste n'est **pas aléatoire**. Il est exactement le même dans chaque nouvelle partie, sans minimum ni maximum autour :

| Poste | Joueurs | Titulaires | Remplaçants |
|---|---:|---:|---:|
| GB | 2 | 1 | 1 |
| DF | 6 | 4 | 2 |
| MT | 5 | 4 | 1 |
| AT | 2 | 2 | 0 |
| **Total** | **15** | **11** | **4** |

Vous n'avez donc jamais d'attaquant remplaçant au départ.

Le jeu dispose de **7 000** pour composer cette équipe. Pour chaque joueur, le jeu calcule ce qu'il peut encore dépenser en moyenne, puis choisit au hasard parmi les joueurs libres de ce poste dont la valeur est proche de cette moyenne. C'est pourquoi :

- la valeur totale de vos 15 joueurs est presque toujours de **6 950 ou 7 000** : aucun départ n'est plus riche qu'un autre ;
- presque tous valent entre **250 et 650** ;
- les grands joueurs ne peuvent jamais être dans votre équipe de départ.

Les autres clubs complètent leur effectif en même temps que vous, un joueur chacun à tour de rôle. Un joueur pris par un autre club ne peut plus être tiré pour vous.

<!-- detailed -->
### Le tirage étape par étape

Les postes sont tirés dans cet ordre : AT, GB, AT, DF, DF, MT, MT, DF, DF, MT, MT, GB, DF, DF, MT. Vous choisissez en premier à chaque tour, avant tous les autres clubs.

Avec $B$ ce qu'il reste des 7 000 et $n$ le nombre de joueurs encore à tirer, la moyenne est $m = B / n$, arrondie à l'inférieur. Le jeu cherche une valeur entre $m - d$ et $m + d$, avec $d = m \times p / 100$ :

| Joueurs encore à tirer ($n$) | Marge $p$ |
|---:|---:|
| 15 | 50 % |
| 8 à 14 | 30 % |
| 4 à 7 | 20 % |
| 1 à 3 | 0 % |

La valeur ne peut jamais dépasser $B$. Tous les joueurs de la fourchette ont la même chance. Avec les valeurs affichées dans le jeu, le premier attaquant vaut donc entre 230 et 690.

Pour les trois derniers joueurs, la marge est nulle : le jeu prend un joueur qui vaut exactement la moyenne ou, s'il n'y en a pas assez, l'un des deux plus proches en dessous. C'est ce qui rend le total si proche de 7 000.
<!-- /detailed -->

## L'argent qu'il vous reste

Votre club commence avec un budget de **8 000**. La valeur de chaque joueur est aussi le salaire qui compte dans ce budget. Comme l'équipe est composée avec 7 000, il vous reste toujours au moins 1 000 pour recruter d'autres joueurs :

| Argent restant | Valeur totale des 15 joueurs | Chance |
|---:|---:|---:|
| 1 000 | 7 000 | 86 % |
| 1 050 | 6 950 | 14 % |
| 1 100 ou plus | 6 900 ou moins | < 0,1 % |

Le budget dépend ensuite du statut de votre club.

<!-- detailed -->
Les 50 supplémentaires viennent des derniers joueurs tirés. Les valeurs vont de 50 en 50 : le jeu ne trouve donc pas toujours un joueur qui vaut exactement ce qu'il lui reste à dépenser, et en prend un légèrement moins cher.
<!-- /detailed -->

## La formation de départ

**C'est toujours le 4-4-2 À plat** : 4 défenseurs, 4 milieux de terrain et 2 attaquants. Les joueurs tirés n'y changent rien. Vous pouvez la modifier dès que vous avez la main sur votre équipe.

Le onze de départ n'est pas aléatoire non plus : à chaque poste, les joueurs qui ont la **plus grande valeur** sont titulaires et les autres remplaçants. Quand plusieurs joueurs ont la même valeur, rien de particulier ne les départage. Les numéros de maillot suivent le même ordre :

| Poste | Titulaires | Remplaçants |
|---|---|---|
| GB | 1 | 12 |
| DF | 2 à 5 | 13, 14 |
| MT | 6 à 9 | 15 |
| AT | 10, 11 | aucun |

La valeur ne fait pas tout : un remplaçant peut avoir un meilleur potentiel qu'un titulaire. Comparez les fiches avant votre premier match.

## Tous les joueurs possibles

Voici les 191 joueurs que vous pouvez espérer dans une équipe de départ. Tout est fixe sauf la dernière colonne, la chance d'avoir le joueur dans une nouvelle partie.

Les aptitudes sont dans l'ordre de la fiche du joueur : Aptitude au tir, Vitesse, Endurance, Technique, Ténacité, Puissance de saut, Volonté.

Les tableaux commencent par les joueurs que vous avez le plus de chances d'obtenir. Sélectionnez le titre d'une colonne pour trier selon celle-ci, et une seconde fois pour inverser l'ordre. La colonne Aptitudes est triée selon l'ensemble des sept notes.

### GB

<!-- sortable 6 -->

| Visage | Joueur | Aptitudes | Potentiel | Valeur | Chance |
|---|---|---|---:|---:|---:|
| ![](../../assets/players/faces/callaghan.png) | Callaghan | C D D D E D C | 8/10 | 350 | 6 % |
| ![](../../assets/players/faces/cabrera.png) | Cabrera | D D C D E C E | 7/10 | 350 | 6 % |
| ![](../../assets/players/faces/ferrante.png) | Ferrante | E D D C D C D | 8/10 | 400 | 10 % |
| ![](../../assets/players/faces/ullrich.png) | Ullrich | E C E D C D C | 8/10 | 400 | 10 % |
| ![](../../assets/players/faces/hamilton.png) | Hamilton | E E E E E B B | 10/10 | 400 | 11 % |
| ![](../../assets/players/faces/guerrero.png) | Guerrero | E D E C E C C | 6/10 | 400 | 11 % |
| ![](../../assets/players/faces/usatov.png) | Usatov | D E E C D C E | 6/10 | 400 | 11 % |
| ![](../../assets/players/faces/van-zand.png) | Van Zand | E D D C E B D | 6/10 | 400 | 10 % |
| ![](../../assets/players/faces/donaldson.png) | Donaldson | D C D C E C D | 7/10 | 450 | 12 % |
| ![](../../assets/players/faces/garrido.png) | Garrido | E D E C D B C | 7/10 | 450 | 12 % |
| ![](../../assets/players/faces/amelin.png) | Amelin | E C E D E A E | 6/10 | 500 | 11 % |
| ![](../../assets/players/faces/versluis.png) | Versluis | E D E C C D D | 7/10 | 500 | 11 % |
| ![](../../assets/players/faces/pinho.png) | Pinho | E D D D E C B | 10/10 | 500 | 11 % |
| ![](../../assets/players/faces/picard.png) | Picard | D E D C E C C | 6/10 | 500 | 11 % |
| ![](../../assets/players/faces/santoro.png) | Santoro | E E E B E B E | 4/10 | 500 | 11 % |
| ![](../../assets/players/faces/morais.png) | Morais | C E E E E C C | 8/10 | 550 | 10 % |
| ![](../../assets/players/faces/monnier.png) | Monnier | D E E B E C D | 4/10 | 550 | 9 % |
| ![](../../assets/players/faces/rinaldi.png) | Rinaldi | E E D C E C C | 6/10 | 550 | 10 % |
| ![](../../assets/players/faces/almeida.png) | Almeida | C D D C E D E | 6/10 | 600 | 4 % |
| ![](../../assets/players/faces/carpentier.png) | Carpentier | D E E C E B C | 10/10 | 600 | 4 % |
| ![](../../assets/players/faces/trevino.png) | Trevino | E E D B D E C | 10/10 | 600 | 4 % |
| ![](../../assets/players/faces/kunz.png) | Kunz | E E E B D C E | 4/10 | 600 | 4 % |
| ![](../../assets/players/faces/donnelly.png) | Donnelly | E E E C D B E | 7/10 | 600 | 4 % |

### DF

<!-- sortable 6 -->

| Visage | Joueur | Aptitudes | Potentiel | Valeur | Chance |
|---|---|---|---:|---:|---:|
| ![](../../assets/players/faces/klimov.png) | Klimov | E E D C D D C | 6/10 | 350 | 6 % |
| ![](../../assets/players/faces/vink.png) | Vink | D D D D D B E | 10/10 | 350 | 6 % |
| ![](../../assets/players/faces/rocha.png) | Rocha | D D D C E E C | 10/10 | 350 | 6 % |
| ![](../../assets/players/faces/primault.png) | Primault | D D D D C C D | 10/10 | 350 | 6 % |
| ![](../../assets/players/faces/moreira.png) | Moreira | C D D E C D E | 10/10 | 400 | 9 % |
| ![](../../assets/players/faces/moreau.png) | Moreau | E C D C E D E | 7/10 | 400 | 9 % |
| ![](../../assets/players/faces/riva.png) | Riva | E E C E B E D | 8/10 | 400 | 8 % |
| ![](../../assets/players/faces/gruber.png) | Gruber | E E D D D E B | 7/10 | 400 | 9 % |
| ![](../../assets/players/faces/robinson.png) | Robinson | D D C D E C C | 8/10 | 400 | 9 % |
| ![](../../assets/players/faces/roman.png) | Román | E E D C C E E | 10/10 | 400 | 9 % |
| ![](../../assets/players/faces/lazarev.png) | Lazarev | E E B C E C E | 8/10 | 400 | 9 % |
| ![](../../assets/players/faces/driessen.png) | Driessen | D C E E E E B | 10/10 | 400 | 10 % |
| ![](../../assets/players/faces/melo.png) | Melo | E C E C E D C | 6/10 | 400 | 10 % |
| ![](../../assets/players/faces/cousin.png) | Cousin | D E B D D E E | 8/10 | 400 | 11 % |
| ![](../../assets/players/faces/bossard.png) | Bossard | D D E C D E C | 6/10 | 400 | 12 % |
| ![](../../assets/players/faces/neumann.png) | Neumann | D D D D C D D | 10/10 | 400 | 13 % |
| ![](../../assets/players/faces/fletcher.png) | Fletcher | E D D E C C C | 7/10 | 400 | 15 % |
| ![](../../assets/players/faces/espinosa.png) | Espinosa | E D E C C D C | 6/10 | 400 | 16 % |
| ![](../../assets/players/faces/turov.png) | Turov | E E C D D E B | 10/10 | 450 | 15 % |
| ![](../../assets/players/faces/van-doorn.png) | Van Doorn | D E D C D E C | 7/10 | 450 | 17 % |
| ![](../../assets/players/faces/lima.png) | Lima | D B E D E D D | 8/10 | 450 | 17 % |
| ![](../../assets/players/faces/marchal.png) | Marchal | E C D C C D D | 8/10 | 450 | 20 % |
| ![](../../assets/players/faces/paoli.png) | Paoli | D E C C D D C | 10/10 | 450 | 21 % |
| ![](../../assets/players/faces/dietrich.png) | Dietrich | E E B D E C D | 6/10 | 450 | 23 % |
| ![](../../assets/players/faces/pearson.png) | Pearson | E C B E D E E | 8/10 | 450 | 23 % |
| ![](../../assets/players/faces/maurer.png) | Maurer | E D C C E D C | 4/10 | 500 | 10 % |
| ![](../../assets/players/faces/taylor.png) | Taylor | E C E C C E C | 6/10 | 500 | 11 % |
| ![](../../assets/players/faces/solano.png) | Solano | D D D C D D D | 6/10 | 500 | 11 % |
| ![](../../assets/players/faces/frolov.png) | Frolov | E D D C C D D | 8/10 | 500 | 10 % |
| ![](../../assets/players/faces/heemskerk.png) | Heemskerk | E E C C C C E | 6/10 | 500 | 10 % |
| ![](../../assets/players/faces/pires.png) | Pires | E E E D B E D | 8/10 | 500 | 11 % |
| ![](../../assets/players/faces/dubois.png) | Dubois | E D D D B D E | 6/10 | 500 | 11 % |
| ![](../../assets/players/faces/pisano.png) | Pisano | E E B D E E C | 10/10 | 500 | 11 % |
| ![](../../assets/players/faces/strau.png) | Strauß | D D D C C E D | 6/10 | 500 | 11 % |
| ![](../../assets/players/faces/gillespie.png) | Gillespie | E E C D B D E | 8/10 | 500 | 11 % |
| ![](../../assets/players/faces/garcia.png) | García | D C D E C C D | 7/10 | 500 | 12 % |
| ![](../../assets/players/faces/muravyev.png) | Muravyev | D B E E D D C | 7/10 | 500 | 12 % |
| ![](../../assets/players/faces/nijman.png) | Nijman | D C D D C E D | 7/10 | 500 | 13 % |
| ![](../../assets/players/faces/branco.png) | Branco | E D B E D D E | 8/10 | 500 | 14 % |
| ![](../../assets/players/faces/jacquet.png) | Jacquet | D E B C E E E | 7/10 | 500 | 15 % |
| ![](../../assets/players/faces/longo.png) | Longo | E C D D D E B | 7/10 | 500 | 16 % |
| ![](../../assets/players/faces/roth.png) | Roth | C D C E E C E | 10/10 | 500 | 17 % |
| ![](../../assets/players/faces/llewellyn.png) | Llewellyn | E B E D C D E | 6/10 | 500 | 18 % |
| ![](../../assets/players/faces/martin.png) | Martín | E C B E E E D | 7/10 | 500 | 18 % |
| ![](../../assets/players/faces/gerber.png) | Gerber | D D E C C D C | 7/10 | 550 | 10 % |
| ![](../../assets/players/faces/del-valle.png) | Del Valle | E D E C D D C | 10/10 | 600 | 2 % |
| ![](../../assets/players/faces/kuznetcov.png) | Kuznetcov | D E D C D C D | 10/10 | 600 | 2 % |
| ![](../../assets/players/faces/de-bruin.png) | De Bruin | D E B D D E D | 10/10 | 600 | 2 % |
| ![](../../assets/players/faces/antunes.png) | Antunes | E E A E E E E | 6/10 | 600 | 2 % |
| ![](../../assets/players/faces/blanchard.png) | Blanchard | E E B E C D E | 7/10 | 600 | 2 % |
| ![](../../assets/players/faces/benedetti.png) | Benedetti | E C B E D E D | 7/10 | 600 | 2 % |
| ![](../../assets/players/faces/zimmermann.png) | Zimmermann | D D D C D C D | 6/10 | 600 | 3 % |
| ![](../../assets/players/faces/burns.png) | Burns | E D E D B E C | 10/10 | 600 | 3 % |
| ![](../../assets/players/faces/caballero.png) | Caballero | E C B D E E D | 6/10 | 600 | 2 % |
| ![](../../assets/players/faces/kulikov.png) | Kulikov | D E E C C D C | 7/10 | 600 | 2 % |
| ![](../../assets/players/faces/de-smet.png) | De Smet | D E B D D D D | 10/10 | 600 | 3 % |
| ![](../../assets/players/faces/bento.png) | Bento | E C E D B E E | 10/10 | 600 | 2 % |
| ![](../../assets/players/faces/brunet.png) | Brunet | D E C E C B E | 7/10 | 600 | 3 % |
| ![](../../assets/players/faces/carlini.png) | Carlini | E D D C C D C | 8/10 | 600 | 2 % |
| ![](../../assets/players/faces/wagner.png) | Wagner | D D C C E D E | 6/10 | 600 | 3 % |
| ![](../../assets/players/faces/dumas.png) | Dumas | E E E D C D B | 8/10 | 650 | < 1 % |
| ![](../../assets/players/faces/fabbri.png) | Fabbri | E E A D E E E | 6/10 | 650 | < 1 % |

### MT

<!-- sortable 6 -->

| Visage | Joueur | Aptitudes | Potentiel | Valeur | Chance |
|---|---|---|---:|---:|---:|
| ![](../../assets/players/faces/serra.png) | Serra | D C E C E D D | 10/10 | 350 | 5 % |
| ![](../../assets/players/faces/neubauer.png) | Neubauer | E C D C D D E | 7/10 | 350 | 5 % |
| ![](../../assets/players/faces/grant.png) | Grant | E D C D E D C | 10/10 | 350 | 5 % |
| ![](../../assets/players/faces/soto.png) | Soto | D D D C D E D | 6/10 | 350 | 5 % |
| ![](../../assets/players/faces/egorov.png) | Egorov | D E C C E E D | 6/10 | 350 | 5 % |
| ![](../../assets/players/faces/svoboda.png) | Svoboda | E B D D D E E | 7/10 | 400 | 10 % |
| ![](../../assets/players/faces/zonneveld.png) | Zonneveld | D C E E D D C | 6/10 | 400 | 10 % |
| ![](../../assets/players/faces/inacio.png) | Inácio | E E C C D E D | 8/10 | 400 | 10 % |
| ![](../../assets/players/faces/vasseur.png) | Vasseur | D E D C D D C | 6/10 | 400 | 10 % |
| ![](../../assets/players/faces/volpe.png) | Volpe | D D D C E E D | 8/10 | 400 | 10 % |
| ![](../../assets/players/faces/frisch.png) | Frisch | C E C D D E E | 7/10 | 400 | 10 % |
| ![](../../assets/players/faces/young.png) | Young | D E E C C E C | 8/10 | 400 | 10 % |
| ![](../../assets/players/faces/ochoa.png) | Ochoa | E E E C C E E | 6/10 | 400 | 10 % |
| ![](../../assets/players/faces/suvorov.png) | Suvorov | D E D D E D B | 10/10 | 400 | 10 % |
| ![](../../assets/players/faces/kuipers.png) | Kuipers | D C D E D D D | 10/10 | 400 | 10 % |
| ![](../../assets/players/faces/araujo.png) | Araújo | C E D C E E C | 6/10 | 400 | 10 % |
| ![](../../assets/players/faces/gaillard.png) | Gaillard | D C D D C C E | 10/10 | 400 | 11 % |
| ![](../../assets/players/faces/greco.png) | Greco | E B D D E E E | 8/10 | 400 | 11 % |
| ![](../../assets/players/faces/pena.png) | Peña | E D C D D D C | 7/10 | 450 | 14 % |
| ![](../../assets/players/faces/petrov.png) | Petrov | E D E C C E C | 8/10 | 450 | 14 % |
| ![](../../assets/players/faces/blom.png) | Blom | E B E D E E E | 6/10 | 450 | 14 % |
| ![](../../assets/players/faces/casco.png) | Casco | D C E D E C E | 7/10 | 450 | 14 % |
| ![](../../assets/players/faces/aubert.png) | Aubert | D E C D D D E | 10/10 | 450 | 13 % |
| ![](../../assets/players/faces/kulagin.png) | Kulagin | E E C C E D D | 6/10 | 500 | 13 % |
| ![](../../assets/players/faces/veldman.png) | Veldman | E C E C D E D | 8/10 | 500 | 13 % |
| ![](../../assets/players/faces/nascimento.png) | Nascimento | C D C D E D D | 8/10 | 500 | 13 % |
| ![](../../assets/players/faces/nicolas.png) | Nicolas | C E D C E E E | 4/10 | 500 | 13 % |
| ![](../../assets/players/faces/rosa.png) | Rosa | E B D E D D C | 10/10 | 500 | 14 % |
| ![](../../assets/players/faces/hofer.png) | Hofer | E D D C C E D | 6/10 | 500 | 13 % |
| ![](../../assets/players/faces/saunders.png) | Saunders | E C C D C D E | 10/10 | 500 | 13 % |
| ![](../../assets/players/faces/rubio.png) | Rubio | D C E D D E C | 8/10 | 500 | 13 % |
| ![](../../assets/players/faces/konovalov.png) | Konovalov | E E C C D C C | 8/10 | 500 | 14 % |
| ![](../../assets/players/faces/karremans.png) | Karremans | C D E D D E C | 8/10 | 500 | 14 % |
| ![](../../assets/players/faces/teixeira.png) | Teixeira | B E E C E E D | 10/10 | 500 | 14 % |
| ![](../../assets/players/faces/faure.png) | Faure | D B E D E D E | 10/10 | 500 | 14 % |
| ![](../../assets/players/faces/garofalo.png) | Garofalo | D E D C C E D | 8/10 | 500 | 14 % |
| ![](../../assets/players/faces/walter.png) | Walter | D D E C C E D | 7/10 | 500 | 16 % |
| ![](../../assets/players/faces/howells.png) | Howells | E B E D D E D | 6/10 | 500 | 16 % |
| ![](../../assets/players/faces/doyle.png) | Doyle | D E D D D E B | 7/10 | 550 | 13 % |
| ![](../../assets/players/faces/rodriguez.png) | Rodríguez | C C D D E E D | 6/10 | 550 | 13 % |
| ![](../../assets/players/faces/dawson.png) | Dawson | C E D D C C E | 8/10 | 600 | 4 % |
| ![](../../assets/players/faces/carretero.png) | Carretero | D D E C C C E | 10/10 | 600 | 4 % |
| ![](../../assets/players/faces/fomin.png) | Fomin | C E E D C C D | 7/10 | 600 | 4 % |
| ![](../../assets/players/faces/aerts.png) | Aerts | C D E C E C E | 8/10 | 600 | 3 % |
| ![](../../assets/players/faces/amaral.png) | Amaral | E C E D D C C | 8/10 | 600 | 3 % |
| ![](../../assets/players/faces/fleury.png) | Fleury | E C C E C D D | 7/10 | 600 | 4 % |
| ![](../../assets/players/faces/gentile.png) | Gentile | C E E C C E E | 4/10 | 600 | 4 % |
| ![](../../assets/players/faces/scholz.png) | Scholz | E B E C D D E | 4/10 | 600 | 3 % |
| ![](../../assets/players/faces/irvine.png) | Irvine | C C E E E D E | 8/10 | 600 | 4 % |
| ![](../../assets/players/faces/jimenez.png) | Jiménez | D D E D E C B | 8/10 | 600 | 3 % |
| ![](../../assets/players/faces/rogov.png) | Rogov | C E E E E D C | 10/10 | 600 | 4 % |
| ![](../../assets/players/faces/kogler.png) | Kogler | E A E E E D E | 7/10 | 650 | < 1 % |
| ![](../../assets/players/faces/gray.png) | Gray | C C D C E D E | 10/10 | 650 | < 1 % |
| ![](../../assets/players/faces/gil.png) | Gil | B E D C E E E | 10/10 | 650 | < 1 % |
| ![](../../assets/players/faces/shashkov.png) | Shashkov | C B E C E E E | 8/10 | 650 | < 1 % |

### AT

<!-- sortable 6 -->

| Visage | Joueur | Aptitudes | Potentiel | Valeur | Chance |
|---|---|---|---:|---:|---:|
| ![](../../assets/players/faces/bakker.png) | Bakker | E E E E E E C | 7/10 | 250 | 2 % |
| ![](../../assets/players/faces/abreu.png) | Abreu | D E E D C D E | 8/10 | 250 | 2 % |
| ![](../../assets/players/faces/hermann.png) | Hermann | D E E D C C D | 8/10 | 300 | 2 % |
| ![](../../assets/players/faces/bell.png) | Bell | C D E D D E D | 7/10 | 300 | 2 % |
| ![](../../assets/players/faces/arias.png) | Arias | E E D C C D E | 10/10 | 300 | 2 % |
| ![](../../assets/players/faces/pavlov.png) | Pavlov | C D E D E E C | 10/10 | 300 | 2 % |
| ![](../../assets/players/faces/de-geus.png) | De Geus | C E C D D D E | 10/10 | 300 | 2 % |
| ![](../../assets/players/faces/monteiro.png) | Monteiro | C C E E D E C | 6/10 | 300 | 2 % |
| ![](../../assets/players/faces/boissier.png) | Boissier | C D E D D E E | 6/10 | 300 | 2 % |
| ![](../../assets/players/faces/bernardi.png) | Bernardi | C D E C E D D | 7/10 | 300 | 2 % |
| ![](../../assets/players/faces/jakobs.png) | Jakobs | C E E E E D D | 7/10 | 300 | 2 % |
| ![](../../assets/players/faces/jacobs.png) | Jacobs | C D D E E E E | 7/10 | 350 | 5 % |
| ![](../../assets/players/faces/tavares.png) | Tavares | C D E E E E D | 7/10 | 350 | 5 % |
| ![](../../assets/players/faces/pedersen.png) | Pedersen | D B E E D E D | 10/10 | 350 | 5 % |
| ![](../../assets/players/faces/jung.png) | Jung | D D E C E C E | 10/10 | 400 | 5 % |
| ![](../../assets/players/faces/jones.png) | Jones | C E D E E D E | 7/10 | 400 | 5 % |
| ![](../../assets/players/faces/lopez.png) | López | C E E D E E D | 4/10 | 400 | 5 % |
| ![](../../assets/players/faces/baranov.png) | Baranov | D E E C D E D | 6/10 | 400 | 5 % |
| ![](../../assets/players/faces/de-vries.png) | De Vries | D D E C C D D | 7/10 | 400 | 5 % |
| ![](../../assets/players/faces/castro.png) | Castro | C E D D D E E | 6/10 | 400 | 5 % |
| ![](../../assets/players/faces/caron.png) | Caron | D D E C D C D | 8/10 | 400 | 5 % |
| ![](../../assets/players/faces/cattaneo.png) | Cattaneo | C E E E E C E | 6/10 | 400 | 5 % |
| ![](../../assets/players/faces/schafer.png) | Schäfer | D C E D E C C | 10/10 | 400 | 5 % |
| ![](../../assets/players/faces/baldi.png) | Baldi | C E D C D E D | 7/10 | 450 | 5 % |
| ![](../../assets/players/faces/schmidt.png) | Schmidt | C C E D D E E | 10/10 | 450 | 5 % |
| ![](../../assets/players/faces/armstrong.png) | Armstrong | D E E D E C B | 8/10 | 450 | 5 % |
| ![](../../assets/players/faces/alonso.png) | Alonso | C E C E E E E | 7/10 | 450 | 5 % |
| ![](../../assets/players/faces/ibanez.png) | Ibáñez | C E C E D E E | 10/10 | 500 | 5 % |
| ![](../../assets/players/faces/ustinov.png) | Ustinov | C C E C D E D | 8/10 | 500 | 5 % |
| ![](../../assets/players/faces/schipper.png) | Schipper | C E D D D C D | 7/10 | 500 | 5 % |
| ![](../../assets/players/faces/esteves.png) | Esteves | C E E E D D C | 7/10 | 500 | 6 % |
| ![](../../assets/players/faces/nielsen.png) | Nielsen | C C C E E D E | 10/10 | 500 | 5 % |
| ![](../../assets/players/faces/messina.png) | Messina | B D E D D E D | 6/10 | 500 | 5 % |
| ![](../../assets/players/faces/ludwig.png) | Ludwig | C D D D D D D | 6/10 | 500 | 5 % |
| ![](../../assets/players/faces/murphy.png) | Murphy | C C E E C E D | 8/10 | 500 | 5 % |
| ![](../../assets/players/faces/morales.png) | Morales | D E E D D E B | 8/10 | 500 | 5 % |
| ![](../../assets/players/faces/teplov.png) | Teplov | D E D E B E E | 7/10 | 500 | 5 % |
| ![](../../assets/players/faces/van-wijk.png) | Van Wijk | C E E D E E C | 6/10 | 500 | 5 % |
| ![](../../assets/players/faces/alekseev.png) | Alekseev | C D D E E D D | 8/10 | 550 | 5 % |
| ![](../../assets/players/faces/de-winter.png) | De Winter | B E E C D E D | 7/10 | 550 | 5 % |
| ![](../../assets/players/faces/mulder.png) | Mulder | C C D E E E C | 6/10 | 600 | 3 % |
| ![](../../assets/players/faces/borges.png) | Borges | C E E D C C E | 7/10 | 600 | 3 % |
| ![](../../assets/players/faces/humbert.png) | Humbert | C E E D E E B | 8/10 | 600 | 3 % |
| ![](../../assets/players/faces/lombardi.png) | Lombardi | C E D C D E E | 8/10 | 600 | 3 % |
| ![](../../assets/players/faces/winkler.png) | Winkler | C C E E E E D | 7/10 | 600 | 3 % |
| ![](../../assets/players/faces/laing.png) | Laing | C D D E D D D | 7/10 | 600 | 3 % |
| ![](../../assets/players/faces/marquez.png) | Márquez | C D D D E E C | 10/10 | 600 | 3 % |
| ![](../../assets/players/faces/fedotov.png) | Fedotov | D E E E B E C | 6/10 | 600 | 3 % |
| ![](../../assets/players/faces/smeets.png) | Smeets | C D C E E E D | 6/10 | 650 | 2 % |
| ![](../../assets/players/faces/galetti.png) | Galetti | C E E E D A E | 10/10 | 650 | 2 % |
| ![](../../assets/players/faces/lefebvre.png) | Lefebvre | C C E C E E E | 10/10 | 650 | 2 % |

<!-- detailed -->
### Cas exceptionnels

Une trentaine d'autres joueurs peuvent apparaître, chacun dans moins d'une nouvelle partie sur 1 000 : Nesterov, Klaassen, Ferrand, Gatti, Weiß, Hunter, Izquierdo, Mitin, Veenstra, Moura, Romano, Moser, Russell, Romero, Sazonov, Schuurman, Figueiredo, Molinari, Winter, Nelson, Muñoz, Sokolov, Breidel, Reis, Berger, Basile, Hoekstra, Simões, Golubev, Carter.
<!-- /detailed -->
