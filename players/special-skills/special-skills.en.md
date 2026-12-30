# Special skills and goal celebrations

Some Special Combos do more than raise abilities and shift a player's [type](../../players/player-types/): they permanently teach the player a hidden **skill** or a **goal celebration** that can trigger during matches.

None of these are shown on the player card. There is no slot limit, and a player can learn all of them.

<!-- detailed -->
Each player carries two hidden bitmasks: a 16-bit mask for match skills (bits `0` to `13`, with bits `14` and `15` unused) and an 8-bit mask for goal celebrations (bits `0` to `5`, with bits `6` and `7` unused). Because every skill has its own bit, learning one never crowds out another.
<!-- /detailed -->

## How learning works

- **One session is enough.** A player learns a skill or celebration the very first time they complete its Special Combo in manual training. Repeating the combo still raises abilities and moves type weights, but does not strengthen the skill itself.
- **Every new signing starts with none.** Players who join your club — at the start of the game or through transfers — begin with zero skills and zero special celebrations, and can only gain them through manual training.
- **Goalkeeper restriction.** **Goalie Runs Up** can only be triggered by a goalkeeper. Every other skill-granting combo can be trained on any player, including goalkeepers.

<!-- detailed -->
In the player database, 628 out of 1,000 players have between 1 and 6 innate match skills (and no special goal celebrations). However, those innate skills are only loaded for opposing teams during matches. When a player is added to your club squad, their entire player record is zeroed before base stats are rolled, so innate skills are never copied over.
<!-- /detailed -->

## Limits and replacing skills

There is **no limit** on how many skills or goal celebrations a player can hold:

- An outfield player can learn all **13** outfield skills and all **6** goal celebrations at the same time (19 total).
- A goalkeeper can learn all **20** (including **Goalie Runs Up**).

Because there is no cap, you never need to make room for a new skill. Once learned, a skill or goal celebration is **permanent** — it cannot be forgotten, removed, or overwritten on that player.

Two special cases behave differently:

- **Captaincy** is team-wide. Multiple players can train **Captaincy**, but only the player who trained it **most recently** is designated as the club's captain. Training **Captaincy** on another player replaces the previous captain.
- **Goal celebrations** are chosen at random. Learning a new celebration does not replace the ones a player already knows. Instead, whenever that player celebrates a goal, the game picks one of their learned celebrations with equal chance. Once a player knows at least one special celebration, they stop using the three default celebrations.

## Match skills

There are **14** match skills in the game's combo table: **11** have direct effects during matches, **1** designates the team captain, and **2** are recorded on the player but never checked during play.

### Shooting and scoring

| Skill | Special Combo(s) | Cards | What it does |
|---|---|---|---|
| Banana Shot | Banana Shot / FK Master / Free Kick Legend | Place Kicks + Shooting / Set Plays + Place Kicks + PK Practice / Place Kicks + Visualising + Mini-camp | Lets the player bend direct free kicks and shots around defenders, and occasionally curl a corner directly towards goal. |
| Bicycle Kick | Bicycle Kick | Shooting + Aerobics + Judo | Lets the player attempt an overhead bicycle kick on high balls in front of goal. |
| Midfield Strike | Midfield Strike | Shooting + Weights + Signing | Keeps powerful shots flying flat and fast for much longer instead of dropping early. |
| Knuckle Shot | Knuckle Shot | Shooting + Oil Therapy + Mini-camp | Occasionally gives ground shots from distance an erratic, dipping swerve. |
| Super Long Shot | Super Long Shot | Shooting + Kicking + Gaming | Lets the player shoot from midfield when the opposing goalkeeper is off their line. |
| Sliding Header | Sliding Header | Sliding + Heading + Spa | Lets the player dive for a faster sliding header instead of a standard header. |

Note the difference between **Midfield Strike** and **Super Long Shot**: **Super Long Shot** is the skill that makes a player decide to shoot from midfield, while **Midfield Strike** makes powerful shots stay airborne and keep their pace for much longer.

<!-- detailed -->
Exact trigger rules for the shooting skills:

- **Banana Shot** (skill `1`, granted by any of the 3 combos):
  - *Corners*: `20%` chance (when the taker is angled towards the goal) to curl the corner directly towards goal.
  - *Free kicks and open-play shots*: on set pieces, or in open play when at least 2 opponents stand along the shot angle, replaces the default fixed curve (`8`) with a randomly chosen curve value from an 8-entry table.
- **Bicycle Kick** (skill `6`): when meeting a high ball (height difference $\ge 4$) in the central goal zone (inside the penalty box, within the central width and close to goal) with time to strike (`< 20`), has a `20%` chance (`1` in `5`) to trigger the bicycle kick animation and shot flag.
- **Midfield Strike** (skill `7`): on powerful shots (shot speed $\ge 120$), sets the ball's anti-drop timer to `30` ticks instead of `10`. While this timer is active, whenever the ball's vertical velocity drops below `6`, it is lifted back to `6` and the timer decreases by `1`.
- **Knuckle Shot** (skill `8`): on a ground shot from distance ($\ge 20$) with enough power/elevation ($\ge 4$), has a `10%` chance to activate the knuckleball flag. Every `8` ticks in flight, the ball reads a 10-step irregular sideways swerve and vertical dip table instead of smooth curve physics.
- **Super Long Shot** (skill `9`): when deciding what to do with the ball on the ground just past the halfway line (attacking zones `18` to `20`), if the opposing goalkeeper is off their line (either in an advanced state or further out than the goal-line band), forces a shot on goal.
- **Sliding Header** (skill `10`): when heading a ball in the box, has a `30%` chance to use the sliding header animation, which also cuts post-header recovery from `50` ticks to `10`.
<!-- /detailed -->

### Dribbling, passing and set pieces

| Skill | Special Combo | Cards | What it does |
|---|---|---|---|
| Scissors Feint | Scissors Feint | Agility + Signing | Gives a small extra chance to beat a tackle in the attacking half with a step-over feint. |
| Roulette Turn | Roulette Turn | Agility + Stretching + Gaming | Gives a small extra chance to spin past a tackle in the attacking half. |
| No-Look Pass | No-Look Pass | Passing + Sprinting + Visualising | Occasionally performs a no-look ground pass in the attacking half. |
| Long Throw | Long Throw | Weights + Aerobics + Spa | Lets the player take long throw-ins into the penalty area from the attacking third. |

<!-- detailed -->
Exact trigger rules for dribbling, passing and set pieces:

- **Scissors Feint** (skill `2`) and **Roulette Turn** (skill `13`): when a defender challenges a dribbler on the ground in the attacking half (attacker's zones `21` to `35`), the game rolls a number from `0` to `99` against the tackle success threshold. If the tackle would normally succeed, a roll below `8` can rescue the dribbler:
  - Even rolls (`0, 2, 4, 6`, up to `4%`) trigger **Scissors Feint**, stunning the defender and playing a short highlight.
  - Odd rolls (`1, 3, 5, 7`, up to `4%`) trigger **Roulette Turn**, spinning past the defender and playing a short highlight.
  - A player with both skills gets the full `0`–`7` window (up to `8%`).
- **No-Look Pass** (skill `11`): on a ground pass in the attacking half (zones `21` to `35`) over a short-to-medium distance, has a `30%` chance to perform a no-look pass with a brief highlight.
- **Long Throw** (skill `12`): when a throw-in is awarded in the attacking third, the game checks whether any on-pitch player has this skill. Players with **Long Throw** are prioritized to take it and the team lines up for a throw into the box; if nobody on the pitch has the skill, the long-throw flag is cleared and a normal throw-in is taken.
<!-- /detailed -->

### Goalkeeper and team roles

| Skill | Special Combo | Cards | What it does |
|---|---|---|---|
| Goalie Runs Up | Goalie Runs Up | Set Plays + Running + Karaoke | **Goalkeepers only.** Lets the goalkeeper rush upfield late in the match when trailing by one goal, and hold the ball slightly longer with it at their feet. |
| Captaincy | Captaincy | Running + Meeting | Makes the player the team's designated captain (leading the team out at kick-off and ceremonies). Only one player holds this designation at a time. |

<!-- detailed -->
Exact rules for goalkeeper and captaincy skills:

- **Goalie Runs Up** (skill `14`, goalkeeper-only combo):
  - *Late-game push*: after the 80th minute, when the goalkeeper's team is trailing by exactly `1` goal and has possession, the goalkeeper pushes forward into the opponent's penalty area.
  - *With the ball at their feet*: raises the nearby-opponent pressure threshold from `2` to `3` and slows the urgency timer, letting the goalkeeper hold or carry the ball slightly longer before passing or clearing.
- **Captaincy** (skill `4`): sets the skill bit on the player and overwrites the club's single designated-captain index. Before each match, the game scores the 11 starting players by a leadership value and gives the designated captain a `+1000` bonus, guaranteeing they lead the team out (if they are not on the pitch, the player with the highest leadership value leads instead).
<!-- /detailed -->

### Unused skills

Two Special Combos record a skill bit on the player that is **never checked anywhere during a match**:

| Skill | Special Combo | Cards | Status |
|---|---|---|---|
| Pivot Turn | Pivot Turn | Agility + Aerobics | Stored on the player, but has no match effect. |
| Offside Trap | Offside Trap | Line Control + Meeting | Stored on the player, but has no match effect. |

Training these combos still gives their normal ability gains and [type](../../players/player-types/) weight changes, so they remain useful for developing a player.

<!-- detailed -->
**Pivot Turn** (skill `3`) is even assigned as an innate skill to 300 players in the player database, while **Offside Trap** (skill `5`) is assigned to none. Neither bit is read by the match engine.
<!-- /detailed -->

## Goal celebrations

There are **6** special goal celebrations, each unlocked by a 3-card Special Combo:

| Celebration | Special Combo | Cards |
|---|---|---|
| Blind Plane | Blind Plane | Set Plays + Freestyling + Weights |
| Rock-A-Bye | Rock-A-Bye | Marking + Mini-game + Oil Therapy |
| Samba Steps | Samba Steps | Analysis + Sliding + Agility |
| Acrobatics | Acrobatics | Countering + Aerobics + Stretching |
| Golden Feet | Golden Feet | Pressuring + Kicking + Meeting |
| Choo-Choo Train | Choo-Choo Train | Line Control + Stretching + Spa |

Goal celebrations are purely visual. They play after a goal under normal celebration conditions — not in practice matches, not when the scoring team is still trailing, and not when already leading by more than 3 goals.

<!-- detailed -->
Goal celebrations are stored as skills `17` to `22` (bits `0` to `5` of the celebration byte). When a player scores under normal celebration conditions:

- If their celebration byte is `0`, one of the `3` default celebrations (`1` to `3`) is picked at random.
- If at least one bit is set, the game collects every learned celebration into a list and picks one uniformly at random (`4` to `9`).
<!-- /detailed -->
