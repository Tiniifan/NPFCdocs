# All Star team

Once a season, the game picks 18 players for the All Star team. They can come from your club, from the other clubs in the league or from clubs abroad. This page explains how each position is judged and what a call-up really gives a player.

In short:

- the game compares **results from the current season**: goals conceded, goals and assists, depending on position;
- [player type](../../players/player-types/), abilities and potential play **no part** for players in your club and the other league clubs;
- a player from your club who is called up goes back about **half a season to a full season** on his potential curve.

## When it happens

| Week | What happens |
|---|---|
| 1st week of March | The 18 players are chosen, then announced |
| 2nd week of March | The All Star friendly. The effect on potential is applied at that point |

Only what was played before the 1st week of March counts. Goals scored in the last weeks of the season are too late.

<!-- detailed -->
A season has 48 weeks, from the 1st week of June (week `0`). The choice is made on entering week `36` and the friendly is in week `37`. By then, Pro League 1 has played 19 of its 22 rounds and Pro League 2 has played 23 of its 28.
<!-- /detailed -->

## Who can be chosen

A player must meet all of these conditions:

- his club is in **Pro League 1** or **Pro League 2**, or is one of the clubs abroad. The Beginner League and the Advanced League are excluded;
- he is **not injured** when the choice is made;
- he has played enough official matches: at least **9** in Pro League 1 or **11** in Pro League 2. Cup matches count too;
- he has **not changed league during the season** after already playing in it. A player bought from a club in another league cannot be chosen until the next season;
- he does not play for the club abroad that the All Stars will face that year.

There is no limit on the number of players from one club, yours included.

<!-- detailed -->
- The minimum is half the league rounds already played, rounded down: $\lfloor 19/2 \rfloor = 9$ and $\lfloor 23/2 \rfloor = 11$. Because cup matches count toward a player's appearances while the minimum is based only on league rounds, cup runs make it easier to qualify.
- For a club abroad, the minimum is half the matches recorded for the player's club while he was available. When a club abroad has no recorded matches, the minimum is `0`, so all of its fit players qualify.
- A substitute who comes on is credited with an appearance, like a starter.
- The All Stars' opponent is drawn at random from 7 clubs abroad.
- The game also excludes players carrying one particular mark in the database. None of its 1,000 players has it, so this never happens with the original data.
<!-- /detailed -->

## How each position is judged

The game gives each player a score that depends on his position, then takes the best in each group. The position is the one on his sheet, not the place you give him in the line-up.

| Position | Places | What counts |
|---|---:|---|
| GK | 2 | Conceding as few goals as possible per match |
| DF | 6 | Conceding few goals per match, **plus** his goals and assists |
| MF | 7 | Goals **and** assists, with equal value |
| FW | 3 | Goals **only** |

- **Goalkeepers and defenders** are judged on the goals their team concedes in the matches they play. Tackles, interceptions and saves are not counted.
- **A defender gains a lot by attacking.** One goal or one assist is worth as much as lowering his average by 0.2 goals conceded per match.
- **A forward's assists are worth nothing.** Only a midfielder or a defender benefits from them.
- **A defensive midfielder is at a disadvantage**: nothing in his score rewards defending.
- If two players have the same score, the one with more appearances goes first.

### Pro League 2 counts for a third

A Pro League 2 player's score is **divided by three**. A forward with 24 goals there is worth the same as one with 8 goals in Pro League 1. For a goalkeeper or a defender, being chosen from Pro League 2 is almost impossible.

<!-- detailed -->
### Formulas

With $G$ goals, $A$ assists, $C$ goals conceded by the team in his matches and $M$ appearances, in all official matches of the season:

| Position | Score in Pro League 1 |
|---|---|
| GK | $100 - \lfloor 20C / M \rfloor$ |
| DF | $100 - \lfloor 5C / M \rfloor + G + A$ |
| MF | $G + A$ |
| FW | $G$ |

In Pro League 2, the result is divided by 3 and the fraction is dropped. The score is then limited to between 0 and 127:

- **Goalkeepers** lose 1 point for every 0.05 goals conceded per match, and hit `0` at 5.0 or more. A Pro League 1 goalkeeper can never exceed `100`, while even a perfect Pro League 2 goalkeeper is capped at $\lfloor 100 / 3 \rfloor = 33$ (beaten by any Pro League 1 goalkeeper conceding fewer than 3.35 goals per match).
- **Defenders** lose 1 point for every 0.20 goals conceded per match, four times less than goalkeepers. A very productive Pro League 1 defender can reach the hard ceiling of `127`, after which extra goals or assists have no further effect.

The final ranking uses one number, which gives priority to the score and then to appearances:

$$256 \times \text{score} + \min(5M,\ 255)$$

The tie-breaker saturates at 51 appearances (never reached before March), so every appearance counts. On an equal score, a domestic player beats a player from a club abroad, who almost always has `0` recorded appearances.

The highest-ranked players in each group fill the starting 11 (in a 4-4-2: 1 GK, 4 DF, 4 MF and 2 FW), and the remaining 7 start on the bench.

A substitute is charged with every goal his team concedes in the match, even those scored before he came on.
<!-- /detailed -->

## Players from clubs abroad

Clubs abroad play very few matches that the game tracks, so their players are not judged on results. Their score comes from **their abilities for their position, with a large share of luck**.

Their number is limited: at most **1 GK, 2 DF, 2 MF and 1 FW**. At least 12 of the 18 places therefore go to Pro League 1 and Pro League 2 clubs, as long as enough players meet the conditions.

<!-- detailed -->
Each of the 10 internal base abilities has a grade from 0 to 5, worth 0, 20, 40, 60, 80 or 100. A weighted average for the position (each column adds up to 64) gives a quality $Q$ from 0 to 100:

| Internal ability | GK | DF | MF | FW |
|---|---:|---:|---:|---:|
| Shooting accuracy | 0 | 2 | 5 | 12 |
| Kicking power | 10 | 3 | 4 | 11 |
| Speed | 10 | 10 | 7 | 5 |
| Stamina | 0 | 5 | 15 | 2 |
| Dribbling | 8 | 2 | 10 | 5 |
| Tackling | 7 | 10 | 6 | 0 |
| Passing | 10 | 2 | 5 | 8 |
| Toughness | 1 | 12 | 5 | 10 |
| Jumping | 10 | 10 | 2 | 3 |
| Willpower | 8 | 8 | 5 | 8 |

The game then draws $x$ at random between $Q/2$ and $Q$:

| Position | Score of a player abroad |
|---|---|
| GK, DF | $1.4 \times x$ |
| MF, FW | $0.015 \times R \times x$, or about $0.285 \times x$ |

$R$ is the number of Pro League 1 rounds played, 19 at that point. This lets the score keep pace with the goals scored in the league.

Because a goalkeeper abroad with $Q = 80$ can roll a score up to `112` while a Pro League 1 goalkeeper can never exceed `100`, clubs abroad almost always fill their quota of 1 GK and 2 DF.
<!-- /detailed -->

## What a call-up gives

### Turning back the potential clock

The potential of a player in your club follows a curve: it rises, stays at its peak, then falls. What moves him along that curve is **the time spent in your club**, which works like a clock starting on the day he arrives.

| Event | Effect on the clock |
|---|---|
| Each week | Moves forward 1 week |
| Return from injury | Moves forward 4 to 16 more weeks |
| **All Star call-up** | **Goes back 24 to 48 weeks** |

A season is 48 weeks. A player called up **every season** therefore ages by only 12 weeks a year on average instead of 48: his peak lasts about four times longer.

The result depends on where he is on his curve:

- **Potential falling:** the bar goes back up, often by one to three levels. If the decline has only just begun, the arrow can point up again.
- **Potential at its peak:** nothing visible, but the decline is pushed back.
- **Potential still rising:** the player goes back to an earlier stage. The bar can **drop a little** at first, and his peak comes later.

The clock never goes below the day he arrived.

<!-- detailed -->
The amount is drawn at random for each player, from 24 to 48 weeks, all equally likely (average: 36). The clock runs from 0 to 384 weeks, or 8 seasons, and potential changes in steps of 12 weeks. A call-up is therefore worth 2 to 4 steps.

Each player has a rising curve and a falling curve, each taken from 6 models. The falling curve decides when the decline starts:

| Falling curve | Decline starts after | Players in the database |
|---:|---|---:|
| 0 | 84 weeks (1.75 seasons) | 105 |
| 1 | 120 weeks (2.5 seasons) | 176 |
| 2 | 120 weeks (2.5 seasons) | 243 |
| 3 | 156 weeks (3.25 seasons) | 267 |
| 4 | 240 weeks (5 seasons) | 150 |
| 5 | 276 weeks (5.75 seasons) | 59 |

Potential is a percentage applied to ability gains in training, with a minimum of 20%. The bar shows one level for every 10 points.
<!-- /detailed -->

### What a call-up does not do

- It adds nothing directly to abilities: higher potential only makes later training more effective.
- It does not take the player away from your club matches.
- It has no lasting effect on players from other clubs: only players in your club have this clock.

A player must still be in your club in the week of the friendly to benefit.

## Coaching the All Stars

The game can offer you the job of coaching the All Star team for the friendly. For that, you must:

1. play a season in Pro League 1 when you were not in it the season before;
2. finish that season in the **top 6**.

The offer comes the following season, in the week of the friendly. Once you accept, it never comes back in that save. If you turn it down (the secretary asks once to reconsider before giving up), staying in Pro League 1 will not bring it back: you would have to be relegated, promoted back to Pro League 1 and finish in the top 6 again.

**Before accepting, think about the call-ups.** As coach, you can replace the players chosen. The list includes the fit players of every club, including yours, with no condition on results or league. The effect on potential goes to the players in the team **after** your changes: this is a chance to give it to the players in your squad whose potential is falling.

The match result does not change the effect on potential. Turning the job down does not cancel it for your players who were already chosen.

## How to get your players chosen

- **Play in Pro League 1.** This is by far the most important condition.
- **Forwards:** focus the goals on one or two players rather than sharing them between four.
- **Midfielders:** an attacking midfielder who scores and sets up goals has the best chance.
- **Defenders:** at equal defensive records, send them forward and let them take set pieces.
- **Goalkeeper:** he depends on the whole team's defence.
- **Give enough playing time** before March, and avoid injuries: an injured player is excluded and his potential ages faster.
