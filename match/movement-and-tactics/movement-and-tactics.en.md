# How your players move

When a player does not have the ball, where they run depends on five things: the zone, the style of play, the players to watch, the player's type, and their abilities together with what the opponent does.

<!-- detailed -->
These five layers interact:

1. The zone sets the team's vertical block and gives every outfield player a moving anchor point.
2. The style of play shifts the team's posture according to the score and the minute.
3. The players to watch override the usual behaviour and tie a defender to one opponent.
4. The player type, or rather the 12 hidden weights behind it, chooses the action: where to go relative to the anchor point, the ball, team-mates and opponents.
5. Abilities and the opponent's situation set the running speed, the effect of fatigue, the offside limit and the defensive triggers.

Distances below are in the game's own units. The pitch goes from `-12288` to `+12288` in length and from `-8192` to `+8192` in width.
<!-- /detailed -->

## Zones

Two settings in Team Tactics set the shape of your team.

- The position of the zone decides how high up the pitch the team plays.
- The length of the zone decides how close together the lines stay. A narrow zone makes a compact block, a long one stretches the team.

Each player has a spot inside this zone, and most of their runs are made around it.

<!-- detailed -->
### How the anchor point is calculated

The position (orange line) is a value $P$ from `0` to `100`. It sets the base depth $b$ of the defensive line, from `-9216` to `-2048`:

$$b = \left\lfloor \frac{7168 \times P}{100} \right\rfloor - 9216$$

The limits (red lines) set the vertical scale $s$ of the zone, from `100` to `200`.

During play, the game keeps updating $s$ and the start $z$ of the active zone. $z$ always stays between $b$ and the ball's predicted position. The depth $y_f$ of each outfield player in the formation is then placed inside the active zone to give their anchor point $y_a$, where $d$ is the direction of attack (`+1` or `-1`):

$$y_a = \left(z + \frac{6 \times s \times (y_f + 8192)}{800}\right) \times d$$

Zone defence, man-marking, triangles, losing a marker, overlaps, diagonal runs and runs into the box are all calculated from this point.
<!-- /detailed -->

## Style of play

You choose attacking, balanced or defensive. The game then adapts to the score, and again from the 75th minute.

| Your choice | Before the 75th minute | From the 75th minute |
|---|---|---|
| Attacking | Attacks when losing, otherwise plays balanced. | Attacks when losing or drawing, stays balanced one goal up, defends two or more up. |
| Balanced | Plays balanced, defends two or more goals up. | Attacks when losing, stays balanced when drawing, defends when winning. |
| Defensive | Plays balanced when losing, otherwise defends. | Plays balanced when losing or drawing, defends when winning. |

When attacking, the team keeps moving up even without the ball, and passes and shoots sooner. When defending, it drops deep, sends fewer players forward and clears the ball more safely.

<!-- detailed -->
A fourth, internal style attacks in every situation.

The posture in use changes four things:

- **Distance the zone drops behind the ball:** `2,048` units when attacking, `4,096` when balanced and `7,168` when defending. When balanced, the zone returns to its base length without the ball.
- **Who joins the attack:** when defending, players leave the formation less easily to go forward.
- **Tempo:** when attacking, the delay after receiving the ball is `0` instead of `20`.
- **Passes and clearances:** when defending, a player under pressure clears the ball or plays safe more readily. When attacking, the choice of pass favours forward options.
<!-- /detailed -->

## Players to watch

You can choose up to three opponents to watch, before the match, at half-time or when you make a substitution. The defender assigned to one of them follows them closely, whatever that defender's type is. The defender is also unlikely to leave them to press the ball, and will not leave them to cover for a team-mate.

<!-- detailed -->
Every defender is given a direct opponent from the positions in the two formations, even when you choose nobody to watch. A defender whose man-marking weight is higher than their zone defence weight, such as a Marker, follows that opponent. Otherwise, like a Seeker, they hold their zone.

When that opponent is a player to watch, three rules apply to the defender:

1. Man-marking is forced, and the 12 weights are ignored.
2. To choose who presses, the game ranks defenders by their distance to the ball carrier. This defender gets a penalty of `576` on the squared distance (the square of `24` tiles), unless the player to watch has the ball.
3. The defender is left out when the team looks for someone to cover a team-mate who is out of position.
<!-- /detailed -->

## Player type

The type sums up what a player likes to do without the ball, such as pressing, holding an area or running behind the defence. See [Player types](../../players/player-types/).

## Abilities

- Speed makes a player run faster.
- Stamina decides how long they last. Running tires them, and the tiredness does not go down during play. Past their limit they slow down. Far past it, they walk and sometimes stop for breath.
- Kicking, technique, toughness, jumping and willpower do not change where a player runs. They matter on the ball, in duels and in headers.

<!-- detailed -->
### Fatigue

Stamina sets a reserve for the match. Each moment spent running adds fatigue, from `0` to `21,600`. Standing still or walking only pauses the increase.

- Once fatigue is above the reserve, running speed and the ability checks linked to fatigue go down along a curve of 65 steps, to about 55%.
- Once fatigue is more than `3,600` above the reserve, runs without the ball are made at walking pace. At each decision, the player has a 1 in 20 chance of stopping to catch their breath.

### Hidden awareness

Two hidden values from `0` to `100` also count. The game does not show or name them.

- Defensive awareness $A_d$ sets how fast a player reacts when pressing, how well they place themselves to block shots, and the distance from which they press: $2048 + 6144 \times A_d / 100$.
- Offensive awareness $A_o$ sets how deep they run into the box: $7168 + 3072 \times A_o / 100$.
<!-- /detailed -->

## The opponent

- Your attackers are held back by the opponent's defensive line, because of offside. A deep line gives them more room.
- Your defenders react to opponents who come into their area, and try to cut off passes to them.

<!-- detailed -->
- **Offside:** the point an attacker aims for is always limited to the deepest outfield defender, or to the ball if it is further forward. A deep line lets Chancers and Sprinters run further.
- **Zone defence:** follows any opponent who comes within `3,072` units of the defender's area.
- **Pressing:** predicts where the ball carrier will be, up to 10 frames ahead.
- **Interception:** stands halfway between the ball and the nearest opponent who does not have it.
- **Losing a marker:** sprints `3,072` units away from an opponent who is within `3,072` units of the anchor point.
- **Blocking shots:** works out the angle from the ball to both posts, taking your goalkeeper's position into account.
<!-- /detailed -->

## Command Options

The Command Options shown on the Manager screen, such as Style and Discipline, change nothing in the matches you manage yourself. According to the game's manual, they are used in ranking matches, where you cannot give orders directly.

<!-- detailed -->
There are four of them: Style, Discipline, Substitutions and Player Selection. Each is a value from `0` to `100` that starts at `50`. They are copied into the profile shared over Wi-Fi and StreetPass. Training, transfers, finances and supporters do not use them either. How much they weigh in ranking matches is `unk`.
<!-- /detailed -->
