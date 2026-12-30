# Player types

Every player has one of 12 types, shown on the player card and in the squad list. The type sums up how a player behaves without the ball: whether they lean towards defending or attacking, and in what way.

It does not change their abilities, and it has no say in what they do when they have the ball.

<!-- detailed -->
Behind the type are 12 hidden weights, 5 defensive and 7 offensive. The type is only a summary of them on a map with two axes. During a match the game does not look at the type: the weights are what move outfield players when they do not have the ball.
<!-- /detailed -->

## The 12 types

| Type | Category | What the player tends to do |
|---|---|---|
| Balanced | Centre / Neutral | A bit of everything, following the position in the formation. |
| Dynamo | Hybrid / Box-to-Box | Roams the pitch and switches quickly between attack and defence. |
| Worker | Hybrid (Man-Mark) | Marks an opponent closely and still supports the attack. |
| Maverick | Hybrid (Zonal) | Protects an area, and breaks forward to score. |
| Stopper | Defensive (Press/Block) | Presses opponents and gets in the way of shots. |
| Backup | Defensive (Zonal Cover) | Holds an area and covers for team-mates. |
| Marker | Defensive (Man-Mark) | Sticks to one opponent and tries to intercept. |
| Seeker | Defensive (Zonal Sweeper) | Guards an area and stops danger early. |
| Explorer | Offensive / Playmaker | Finds space to receive the ball and keeps play moving. |
| Sprinter | Offensive (Direct Runner) | Bursts forward at speed. |
| Creator | Offensive (Support/Link) | Offers passing options and creates chances. |
| Chancer | Offensive (Poacher) | Loses their marker and looks for the goal. |

<!-- detailed -->
When the type of a player is hidden on a screen, for example because they have not been scouted, the game uses the special value `13` instead of a type from `0` to `11`.

## The 12 hidden weights

Each weight goes from `0` to `100`. The game does not name them, so the names below are descriptions.

| No. | Weight | Side |
|---:|---|---|
| 0 | Zone defence | Defence |
| 1 | Man-marking | Defence |
| 2 | Pressing | Defence |
| 3 | Blocking shots and covering the goal | Defence |
| 4 | Intercepting passes | Defence |
| 5 | Offering a short pass | Attack |
| 6 | Forming a triangle | Attack |
| 7 | Losing a marker | Attack |
| 8 | Overlapping the ball carrier | Attack |
| 9 | Diagonal run to draw defenders | Attack |
| 10 | Run onto a through ball, on the offside line | Attack |
| 11 | Run into the box | Attack |

Two awareness values, also from `0` to `100`, go with them:

- Defensive awareness: how fast a player reacts when pressing, from how far they press, and how well they place themselves to block shots.
- Offensive awareness: how deep they run into the box.
<!-- /detailed -->

## The type map

| | Top: close to players | Bottom: into space |
|---|---|---|
| Left: when defending | follows and marks an opponent | guards an area |
| Right: when attacking | stays near team-mates and offers passes | runs where nobody is, towards goal |

This is why Worker and Maverick are both in the middle from left to right (they defend and attack about equally) but at opposite ends. A Worker marks an opponent, then gives team-mates a passing option. A Maverick guards an area, then goes for goal on their own.

```typemap
0 Balanced
1 Dynamo
2 Worker
3 Maverick
4 Stopper
5 Backup
6 Marker
7 Seeker
8 Explorer
9 Sprinter
A Creator
B Chancer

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
### How a player is placed on the map

The full map has 101 × 101 squares; the one above shows one point in five. The game turns the 12 weights into a point $(X, Y)$, each from `0` to `100`, and reads the type found there.

- $X$ goes from defence (`0`) to attack (`100`).
- $Y$ goes, for a defensive player, from marking and pressing (`0`) to zone and covering (`100`). For an attacking player, it goes from passing support (`0`) to looking for goal (`100`).

Each weight $w_i$ counts through this matrix, whose coefficients are written $m_{i,c}$ for column $c$:

| No. | Weight | Column 0 (X: defence or attack) | Column 1 (Y: attacking style) | Column 2 (Y: defending style) | Column 3 (Y: overall style) |
|---:|---|---:|---:|---:|---:|
| 0 | Zone defence | `-1` | `0` | `+4` | `0` |
| 1 | Man-marking | `-1` | `0` | `-3` | `0` |
| 2 | Pressing | `-1` | `0` | `-1` | `-1` |
| 3 | Blocking shots and covering | `-1` | `0` | `+1` | `+1` |
| 4 | Intercepting passes | `-1` | `0` | `+1` | `-1` |
| 5 | Offering a short pass | `+1` | `-2` | `0` | `0` |
| 6 | Forming a triangle | `+1` | `-3` | `0` | `0` |
| 7 | Losing a marker | `+1` | `+2` | `0` | `0` |
| 8 | Overlapping the ball carrier | `+1` | `0` | `0` | `-2` |
| 9 | Diagonal run | `+1` | `0` | `0` | `+1` |
| 10 | Run onto a through ball | `+1` | `+2` | `0` | `0` |
| 11 | Run into the box | `+1` | `+3` | `0` | `0` |

For a column $c$ and a scale $S$:

- $P$ is the sum of $w_i \cdot m_{i,c}$ over the positive coefficients, and $W_P$ is the total of those coefficients.
- $N$ is the sum of $w_i \cdot |m_{i,c}|$ over the negative coefficients, and $W_N$ is the total of their absolute values.

$$\text{axis}(c, S) = \text{clamp}_{[-50, 50]}\!\left(\left\lfloor \frac{P \cdot S}{100 \cdot W_P} \right\rfloor - \left\lfloor \frac{N \cdot S}{100 \cdot W_N} \right\rfloor\right)$$

The coordinates are then:

$$\Delta X = \text{axis}(0, 240), \qquad X = \Delta X + 50$$
$$\Delta Y = \text{axis}\!\left(1, \max(0, \Delta X + 30)\right) + \text{axis}\!\left(2, \max(0, 30 - \Delta X)\right) + \text{axis}(3, 50)$$
$$Y = \text{clamp}_{[0, 100]}(\Delta Y + 50)$$

### Size of each area

| ID | Type | X range | Y range | Squares (of 10,201) |
|---:|---|---:|---:|---:|
| 0 | Balanced | 28–70 | 30–71 | 1,017 |
| 1 | Dynamo | 45–81 | 12–46 | 939 |
| 2 | Worker | 21–69 | 0–33 | 878 |
| 3 | Maverick | 22–67 | 67–100 | 865 |
| 4 | Stopper | 0–32 | 22–56 | 900 |
| 5 | Backup | 8–41 | 57–92 | 895 |
| 6 | Marker | 0–29 | 0–26 | 672 |
| 7 | Seeker | 0–28 | 53–100 | 734 |
| 8 | Explorer | 57–88 | 57–90 | 866 |
| 9 | Sprinter | 70–100 | 30–67 | 827 |
| 10 | Creator | 65–100 | 0–36 | 898 |
| 11 | Chancer | 65–100 | 64–100 | 710 |
<!-- /detailed -->

## How to change a player's type

- Only training sessions with cards change the type. Matches, practice matches and daily automatic training do not.
- Each card pushes the player a little in one direction. A session uses one, two or three different cards.
- Some sets of cards form a special combo. The combo's effect then replaces the effects of the separate cards.

<!-- detailed -->
### What a session does to the weights

- If the cards form a special combo, only the combo's values are applied. Otherwise the values of the cards are added up, limited to `[-30, +30]` per weight and per session.
- Unlike abilities, the weights and the awareness values do not depend on the player's potential: the values are added as they are.
- A weight can be stored up to `255`, but it counts as `100` at most for the type and in matches. Awareness stays between `0` and `100`.
- The type is worked out again right after the session.
- Full matches and practice matches change match statistics, fatigue, injuries and familiarity with a position, but never the weights, the awareness values or the type. Daily automatic training, for players without a session or injured, only changes abilities, by a reduced amount.

### The 32 cards

The defensive values are in the order of weights 0 to 4, the offensive values in the order of weights 5 to 11. Awareness is `[defensive, offensive]`. The last column is the main direction on the type map.

| ID | Card | Defence | Attack | Awareness | Direction |
|---:|---|---|---|---|---|
| 0 | Analysis | `[0, 0, -2, +2, -2]` | `[-2, +2, +2, 0, 0, +2, -2]` | `[0, 0]` | ↘ Attack / Box |
| 1 | Marking | `[-4, +5, 0, -2, +4]` | `[+1, -2, 0, -2, 0, 0, 0]` | `[+2, 0]` | ↖ Defence / Man-Mark |
| 2 | Pressuring | `[+2, 0, +6, -2, -2]` | `[-2, 0, 0, 0, 0, -2, 0]` | `[+2, 0]` | ↖ Defence / Press |
| 3 | Countering | `[-1, -1, -4, 0, +3]` | `[-2, -2, -2, +4, +3, 0, +2]` | `[0, +1]` | ↘ Attack / Direct |
| 4 | Mini-game | `[0, 0, 0, 0, -1]` | `[+4, +2, 0, 0, -3, 0, -2]` | `[+1, +1]` | ↗ Attack / Support |
| 5 | Line Control | `[+5, -4, 0, 0, 0]` | `[+1, 0, -2, 0, 0, 0, 0]` | `[+2, 0]` | ↙ Defence / Zone |
| 6 | Set Plays | `[-2, 0, 0, +2, -2]` | `[0, 0, +2, -2, 0, 0, +2]` | `[0, +1]` | ↘ Attack / Box |
| 7 | Dribbling | `[0, 0, 0, 0, 0]` | `[-2, 0, 0, +2, 0, 0, 0]` | `[0, +2]` | Neutral (Overlap) |
| 8 | Place Kicks | `[0, 0, -2, 0, 0]` | `[0, 0, 0, 0, 0, 0, +2]` | `[0, +1]` | ↘ Attack / Box |
| 9 | Shooting | `[0, 0, 0, 0, -2]` | `[0, 0, +2, 0, -2, 0, +2]` | `[0, +2]` | ↘ Attack / Box |
| 10 | Passing | `[0, 0, 0, 0, 0]` | `[0, 0, 0, -2, 0, +2, 0]` | `[0, +2]` | ↓ Through-Ball |
| 11 | Freestyling | `[0, 0, 0, 0, 0]` | `[+2, 0, 0, 0, 0, 0, -2]` | `[+1, +1]` | ↑ Support |
| 12 | Sliding | `[+2, -2, 0, 0, +2]` | `[0, 0, -2, 0, 0, 0, 0]` | `[+2, 0]` | ↙ Defence / Zone |
| 13 | Heading | `[0, 0, 0, 0, 0]` | `[0, 0, 0, 0, 0, -2, +2]` | `[+2, 0]` | Neutral (Box) |
| 14 | Running | `[-2, 0, 0, 0, 0]` | `[0, 0, 0, +2, +2, 0, -2]` | `[+1, +1]` | ↗ Attack / Runner |
| 15 | Weights | `[0, +2, +2, -2, 0]` | `[0, 0, -2, 0, 0, 0, 0]` | `[+1, +1]` | ↖ Defence / Man-Mark |
| 16 | Kicking | `[0, 0, 0, +2, 0]` | `[-2, 0, 0, 0, 0, 0, 0]` | `[+1, +1]` | ↙ Defence / Cover |
| 17 | Sprinting | `[0, 0, 0, 0, 0]` | `[0, -2, 0, 0, +2, 0, 0]` | `[+1, +1]` | ↓ Decoy / Direct |
| 18 | Agility | `[0, 0, 0, 0, 0]` | `[0, +2, 0, 0, -2, 0, 0]` | `[+1, +1]` | ↑ Triangle Link-Up |
| 19 | Aerobics | `[0, 0, 0, 0, 0]` | `[+2, 0, 0, 0, 0, 0, -2]` | `[+1, +1]` | ↑ Support |
| 20 | Stretching | `[0, 0, 0, 0, 0]` | `[0, 0, +2, -2, 0, 0, 0]` | `[+1, +1]` | ↓ Lose Marker |
| 21 | Oil Therapy | `[+2, 0, +2, 0, -2]` | `[0, 0, 0, 0, -2, 0, 0]` | `[0, 0]` | ↖ Defence / Press |
| 22 | Meditation | `[0, 0, 0, +2, 0]` | `[0, 0, -2, 0, 0, 0, 0]` | `[0, 0]` | ↙ Defence / Cover |
| 23 | Signing | `[-2, 0, -2, 0, 0]` | `[-2, 0, +2, +2, 0, 0, +2]` | `[0, 0]` | ↘ Attack / Poacher |
| 24 | PK Practice | `[0, 0, 0, -2, 0]` | `[0, 0, 0, 0, +2, 0, 0]` | `[0, 0]` | → Attack |
| 25 | Judo | `[0, 0, -2, 0, +2]` | `[0, 0, +2, 0, 0, 0, -2]` | `[0, 0]` | Neutral |
| 26 | Visualising | `[0, 0, 0, -2, -2]` | `[-2, 0, 0, +2, +2, +2, 0]` | `[0, 0]` | → Attack |
| 27 | Meeting | `[-2, +2, 0, 0, 0]` | `[+4, 0, -2, 0, 0, -2, 0]` | `[+1, 0]` | ↑ Support / Marking |
| 28 | Spa | `[0, +2, +2, 0, 0]` | `[0, -2, 0, -2, 0, 0, 0]` | `[0, 0]` | ← Defence |
| 29 | Mini-camp | `[0, -2, 0, +2, 0]` | `[-2, 0, 0, 0, 0, +2, 0]` | `[0, 0]` | ↓ Zone / Through-Ball |
| 30 | Gaming | `[0, 0, 0, 0, +2]` | `[+2, 0, 0, 0, -2, 0, -2]` | `[0, 0]` | ↖ Defence / Support |
| 31 | Karaoke | `[+2, -2, 0, 0, 0]` | `[0, +2, 0, -2, 0, -2, +2]` | `[0, 0]` | ↓ Zone / Box |

### Special combos that move the type the most

These are the combos for outfield players with the largest move $(\Delta X, \Delta Y)$ in one session, starting from a player whose weights are all `50`.

| Direction / target types | Combo | Cards required | `(ΔX, ΔY)` |
|---|---|---|---:|
| ← Defence / Stopper | Iron Defence | Marking + Pressuring | `(-9, -2)` |
| ↖ Marker / Worker | Marking Transfer | Marking + Gaming | `(-5, -4)` |
| ↖ Marker / Stopper | Relentless Pressure | Pressuring + Weights + Mini-camp | `(-6, -3)` |
| ↖ Worker / Marker | Tough Midfielder | Pressuring + Dribbling + Sliding | `(-3, -5)` |
| ↖ Worker / Marker | Dogged Marker | Marking + Running | `(-3, -4)` |
| ↙ Seeker / Backup / Maverick | Blocking | Sliding + Stretching | `(-5, +4)` |
| ↙ Seeker / Backup | The Chain | Analysis + Marking + Line Control | `(-3, +4)` |
| ↙ Backup / Stopper | Brick Wall | Kicking + Meditation | `(-5, +2)` |
| → Attack / Sprinter | Star Striker | Place Kicks + Aerobics + Signing | `(+8, 0)` |
| → Attack / Sprinter | Goal Sniffer | Oil Therapy + Meditation + Visualising | `(+5, 0)` |
| ↘ Chancer / Explorer | Lucky Chance | Countering + Signing + PK Practice | `(+6, +2)` |
| ↘ Chancer / Explorer | Driving Shot | Countering + Shooting + Sprinting | `(+5, +3)` |
| ↘ Explorer / Chancer | Diagonal Run | Running + Visualising | `(+3, +3)` |
| ↗ Dynamo / Creator | Overlapping | Countering + Running | `(+3, -2)` |
| ↗ Creator / Dynamo | Team Love | Oil Therapy + Signing + Meeting | `(+3, -1)` |
<!-- /detailed -->

## Which training to aim for

Choose your player's current type. For each other type, the table gives the combo or card to repeat.

```training
training.json
```

- Repeat the training and stop as soon as the player has the type you want. Going further can push them into another area.
- "Sessions" is a typical number. It varies a lot from one player to another, because two players of the same type are not at the same spot on the map.
- "Chance" says how often this worked, within 12 sessions per step, when tried on the 1,125 opponent players stored in the game. Your own players may react differently.
- Training also changes the player's abilities. This table only looks at the type.

<!-- detailed -->
The table is computed with the card values and the map above: each option is applied over and over to every opponent player of the starting type, for at most 12 sessions. When no single option reaches 70%, a stop on an intermediate type is tried.

## What the weights do in a match

With the ball, an outfield player's actions depend on their abilities, their stronger foot and their special skills. Without the ball, each new action is one of the 12 behaviours, chosen with the 12 weights.

### How an action is chosen

Most choices are a random draw. The game takes the smallest non-zero weight $w_{\min}$ among the behaviours available, then replaces each non-zero weight:

$$w'_i = w_i - w_{\min} + 20$$

The chance of each behaviour is proportional to $w'_i$. Thanks to the `+20`, a secondary behaviour can still come up, but highly trained weights come up much more often.

**When defending**, the team first gives each defender the roles they may take: compulsory pressing, optional pressing, blocking shots or covering, intercepting.

- With compulsory pressing, the player presses at once.
- If the opponent they mark is flagged as a threat, they mark them at once.
- With no role, they always choose zone defence, or man-marking if that weight is strictly higher.
- With one or more roles, they draw between the higher of zone defence and man-marking (zone defence if equal) and the behaviours their roles allow: pressing, blocking shots, intercepting.

**When attacking**, a player with no active support role jogs to hold their place in the formation. The others draw from the offensive behaviours, with two limits:

- More than `6,144` units from the ball (a squared distance above `576` tiles), they cannot offer a short pass or form a triangle.
- More than `1,024` units behind the ball, they cannot lose a marker, make a diagonal run or run onto a through ball.

### The 12 behaviours in detail

Distances are in the game's own units. The pitch goes from `-8192` to `+8192` in width ($x$) and from `-12288` to `+12288` in length ($y$). The anchor point is the player's spot in the active zone (see [How your players move](../../match/movement-and-tactics/)).

Defensive behaviours:

- **Zone defence:** closes in towards the centre as the formation drops back. Follows the opponent nearest to the anchor point if they come within `3,072` units of it, otherwise holds the shape of the zone.
- **Man-marking:** closes in the same way, but follows the assigned opponent at any distance. With nobody assigned, takes the nearest opponent within `3,072` units.
- **Pressing:** goes for the ball carrier, predicting their position up to 10 frames ahead. High defensive awareness $A_d$ shortens the hesitation, improves the approach on the goal side and extends the range, which is $2048 + 6144 \times A_d / 100$. The challenge starts within `2,120` units, and the player closes in to `328` units to win the ball.
- **Blocking shots and covering the goal:** when ahead of the ball, sprints back towards their own goal. When the ball is in the central corridor ($|x| \le 5120$), works out the angle to both posts, looks at where the goalkeeper is, and moves to the uncovered side, more accurately with high defensive awareness. Within `30` units of the shooting line, blocks with their body.
- **Intercepting passes:** picks the nearest opponent other than the ball carrier, stands halfway between them and the ball, slightly on the goal side, then sprints `1,536` units forward to cut out the pass.

Offensive behaviours:

- **Offering a short pass:** moves to `2,560` units from the ball, halfway between their current direction from the ball and a 45° diagonal towards the opponent's goal.
- **Forming a triangle:** finds the two team-mates nearest to the anchor point and moves `3,072` units away, at about 60° from the line between them.
- **Losing a marker:** if the opponent nearest to the anchor point is within `3,072` units, sprints `3,072` units directly away from them, staying on the pitch.
- **Overlapping the ball carrier:** keeps their width and sprints to `2,048` units ahead of the ball, limited by the offside line.
- **Diagonal run:** near the offside line, comes back `3,072` units. When deeper, sprints `3,072` units forward and `3,072` to the side. This pulls defenders out of position.
- **Run onto a through ball:** if a passing lane is open ahead, calls for the ball and sprints into it. Otherwise waits on the offside line.
- **Run into the box:** cuts inside, halving their distance from the centre ($x / 2$), and goes as deep as $7168 + 3072 \times A_o / 100$, where $A_o$ is offensive awareness. That is at most `10,240`, with the goal line at `12,288`.

### Main behaviours of each type

| Type | Place on the map | Main behaviours |
|---|---|---|
| Balanced | Centre | An even mix of defence and attack. No behaviour stands out, and the player adapts to the role given by the formation. |
| Dynamo | Centre right, upper | Leans slightly towards attack: overlaps, short passes and triangles with the ball; pressing and man-marking without it. |
| Worker | Centre, top | As much defence as attack: a lot of man-marking and pressing, then short passes, triangles and overlaps going forward. |
| Maverick | Centre, bottom | As much defence as attack: zone defence and covering, then runs into the box, runs onto through balls and losing markers. |
| Stopper | Far left, middle | Very defensive: pressing, blocking shots and intercepting, with a slight preference for man-marking over zone defence. |
| Backup | Left, lower middle | Zone defence and covering, with some intercepting. Stays disciplined and fills the gaps behind team-mates. |
| Marker | Far left, top | Man-marking, pressing and intercepting. Man-marking outweighs zone defence. |
| Seeker | Far left, bottom | Zone defence, covering and intercepting. Zone defence is at least equal to man-marking. |
| Explorer | Right of centre, lower | Losing markers, diagonal runs and runs onto through balls, with some zone defence and covering. |
| Sprinter | Far right, middle | Overlaps and diagonal runs, which stretch the defence. |
| Creator | Far right, top | Short passes, triangles and overlaps. Keeps offering passing angles. |
| Chancer | Far right, bottom | Runs into the box, runs onto through balls and losing markers, plus diagonal runs. Plays on the offside line. |
<!-- /detailed -->

## Goalkeepers

A goalkeeper's type only matters if you field them as an outfield player.

<!-- detailed -->
In goal, they follow their own behaviour, which uses neither the 12 weights nor the type.
<!-- /detailed -->
