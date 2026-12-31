# Season events

An **event** is a scene that the game starts by itself at the beginning of a week: an announcement from the secretary, a press conference, a player leaving. The **calendar** sets the weeks when these events can happen. It covers the whole season, from June to May, and does not depend on the dates of your matches.

This page presents each event: when it happens, what triggers it and what it changes for your club.

In short:

- the calendar holds **six** events, all listed below. There is no other one, and no random event such as a sponsor or a surprise tournament;
- they bring only three kinds of change: the **new manager**, the **departures** of players and the **All Star team**;
- a player you never use can ask to leave, even if his contract is renewed.

## The calendar

| When | Event | Effect |
|---|---|---|
| 1st week of June | [Players who want more play time](#players-who-want-more-play-time), then a word about the new season | Players can leave |
| 2nd week of June | [A new manager in your league](#a-new-manager-in-your-league) | A club changes manager |
| 1st week of July to 4th week of August | [Departures of players without a contract](#players-without-a-contract) | Players can leave |
| 1st week of January | Reminder of the transfer deadline (4th week of January) | None |
| 1st week of March | Announcement of the [All Star team](#all-star) | 18 players are chosen |
| 2nd week of March | [All Star friendly](#all-star) | Your chosen players gain time on their potential |

<!-- detailed -->
A season has 48 weeks, counted from `0` (1st week of June). The events are in weeks `0`, `1`, `4` to `11`, `28`, `36` and `37`. When a week has an event, it plays as soon as the week begins, before you can do anything else.
<!-- /detailed -->

## A new manager in your league

At the start of a season, the secretary can announce that a club in your league has a new manager. A press conference follows, with his Mii and a newspaper. He is a real player: someone whose team you received through **StreetPass** and played against in an earlier season. He remembers your match, and what he says depends on the result:

| Your match against him | What he says |
|---|---|
| You won | He wants revenge |
| You drew | He has unfinished business with you |
| You lost | He praises your team spirit |

### How to trigger it

1. Receive a team through StreetPass.
2. Play a **friendly** against it, at the Stadium. A practice match does not count, and neither does a match against a SpotPass team, a purchased team or an opponent in local wireless or online.
3. Wait. He arrives at the start of the **second season after** the match: a friendly played during season 3 can bring him in season 5.

The result does not matter: a win, a draw and a loss give the same chance.

Some conditions can prevent it:

- a club can only change manager if it is in **your league**, had a **poor previous season** and has kept the same manager for at least three seasons. The first press conference is therefore possible in **season 3**;
- his name must be different from yours and from that of every manager who already arrived this way;
- the game remembers **10 managers** at most. When the list is full, new opponents are not added;
- there is only **one** new manager per season. If several are ready, one is picked at random and **the others are forgotten**. A manager who is ready when no club is available is forgotten too.

To see several of them, spread your StreetPass friendlies over several seasons. A forgotten manager can come back: you only need to play another friendly against him.

<!-- detailed -->
### Exact timing

Each remembered manager has a season counter. It starts at 0 and goes up by 1 every 2nd week of June. He is ready when it reaches 2. A friendly played in the 1st week of June comes just before this count, so the wait is one season shorter.

| Friendly played | He is ready |
|---|---|
| Season $N$, 1st week of June | Season $N+1$ |
| Season $N$, any later week | Season $N+2$ |

Playing again against a manager already in the list changes nothing: neither the score he remembers nor his counter.

### Which club he joins

A club is a candidate if it meets these three conditions:

- it is in your current league;
- last season, it finished in the bottom half of this league: 4th or lower in the Beginner League and the Advanced League, 5th or lower in Pro League 2, 7th or lower in Pro League 1. A club that has just come from another league always meets this condition;
- its last change of manager was at least 3 seasons ago. All clubs start at 0 in a new game, and the count goes up just before the check.

The candidate with the highest score gets the manager:

$$3 \times P + 2 \times Y$$

$P$ is its rank last season, counting from 0 for the champions (half the size of the league for a club that has just arrived). $Y$ is the number of seasons since its last change of manager, up to 99.

### Other limits

The manager's Mii must be valid. One more condition, on the data of the StreetPass team, is `unk`.
<!-- /detailed -->

### What it changes

The Mii of the new manager appears on the club's information screen. That is all: the club keeps its name, its players, its formation and its place in the league. It does not become stronger or weaker, and it does not take the players of the StreetPass team.

## Players who leave

### Players who want more play time

In the 1st week of June, a player can leave because he played too little the season before. **Renewing his contract does not protect him.** The risk depends on his share of the club's official matches, not counting those he missed while unavailable:

| Matches played last season | Risk of leaving |
|---|---:|
| None | 36% |
| 5% | 13% |
| 10% | 7% |
| 15% | 4% |
| 20% | 2% |
| 29% or more | 0% |

Only players who have already spent two seasons with you are concerned, counting the season they arrived in. A recent signing can stay on the bench without risk.

**To keep a substitute, give him about one official match in three.** Even one or two matches in the season greatly reduce the risk.

<!-- detailed -->
The share is $\lfloor 100 \times \text{appearances} / \text{matches while available} \rfloor$. A player with no available match in the season is not tested. Each player is drawn separately.

| Share | Risk | Share | Risk | Share | Risk |
|---:|---:|---:|---:|---:|---:|
| 0 | 36% | 7 | 10% | 14 to 16 | 4% |
| 1 | 28% | 8 | 9% | 17 to 18 | 3% |
| 2 | 22% | 9 | 8% | 19 to 22 | 2% |
| 3 | 18% | 10 | 7% | 23 to 28 | 1% |
| 4 | 16% | 11 to 12 | 6% | 29 and more | 0% |
| 5 | 13% | 13 | 5% | | |
| 6 | 12% | | | | |

A player's season counter starts at 1 when he joins during a season, or at 0 when he signs after its last official match. It goes up by 1 at the start of each season, and the player is tested from 3.
<!-- /detailed -->

### Players without a contract

All contracts expire after your last official match of the season. The game gives you until the end of June to renew them. From the 1st week of July, every player without a new contract can leave, and the risk grows each week:

| Week | Risk this week | Total risk since July |
|---|---:|---:|
| July, 1st week | 20% | 20% |
| July, 2nd week | 20% | 36% |
| July, 3rd week | 30% | 55% |
| July, 4th week | 30% | 69% |
| August, 1st week | 40% | 81% |
| August, 2nd week | 50% | 91% |
| August, 3rd week | 70% | 97% |
| August, 4th week | 100% | 100% |

At the end of August, no player without a contract is left.

### Where they go

In both cases, the player joins another club, stays without a club, or **retires**. He retires if his potential clock has reached about **6 seasons**. An [All Star call-up](../all-star/) turns this clock back, so it also delays that moment.

<!-- detailed -->
The limit is 288 weeks on the potential clock, which goes from 0 to 384. Injuries move it forward.
<!-- /detailed -->

## All Star

In the 1st week of March, the game picks **18 players** for the All Star team, mostly based on their results this season. Yours can be among them if your club is in **Pro League 1** or **Pro League 2**. The team plays a friendly the following week.

A call-up takes your player back half a season to a full season on his potential curve, so his decline comes later. The game can also offer you the job of coaching the team.

To find out how the players are chosen and how to get yours in, see the [All Star](../all-star/) page.

## The end of the season

These announcements have no fixed date. They come after your **last official match** of the season:

- the club's standing goes up or down, and the budget follows;
- the prize money from the cups is added to the next budget;
- the players' contracts expire.

The end of each of your **first three seasons** also adds new teams to the list of purchasable opponents at the Stadium: two focused training teams and one challenge team each time. These teams were sold on the Nintendo eShop.

A last message closes the season in the 4th week of May.

## Announcements that depend on your players

At the start of any week, the game can also tell you that:

- a player got injured in training;
- a player is back from injury;
- a player you made an offer to has given his answer.

These follow from your choices and from your players' fatigue. They are not part of the calendar.
