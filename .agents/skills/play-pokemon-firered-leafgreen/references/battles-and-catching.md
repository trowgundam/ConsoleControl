# Battles and catching

## Read the battle screen

A normal battle alternates between a command choice and the resolution of one turn. Before choosing, note:

- whether the opponent is wild or owned by a Trainer;
- both active Pokemon, levels, HP bars, and visible status abbreviations;
- the active party member's remaining HP and likely speed;
- the current objective, such as win, catch, escape, scout, or preserve PP.

The four-action menu is a two-by-two grid:

| Position | Action |
|---|---|
| Top left | FIGHT |
| Top right | BAG |
| Bottom left | POKEMON |
| Bottom right | RUN |

The cursor remembers prior positions. Inspect it instead of assuming it begins on `FIGHT`.

## Choose a move

`FIGHT` opens up to four moves in another two-by-two grid. The screen shows the selected move's PP and type. A confirms. B returns to the action menu. Select begins move-reordering mode in ordinary non-link battles, so avoid Select unless reordering is intentional.

Prefer a move by checking, in order:

1. Whether it can affect the target. Type immunity, an ability such as Levitate, or a move rule can make it fail.
2. Type effectiveness. A dual-type target applies both type multipliers.
3. Whether the move uses the attacker's stronger attacking stat under the games' type-based physical and special split.
4. Power, accuracy, PP, secondary effects, recoil, charging, or lock-in risk.
5. Whether a setup, healing, status, or switching turn is safer than direct damage.

FireRed and LeafGreen predate the per-move physical and special icons used in later generations:

- Physical types are Normal, Fighting, Flying, Poison, Ground, Rock, Bug, Ghost, and Steel. They use Attack against Defense.
- Special types are Fire, Water, Grass, Electric, Psychic, Ice, Dragon, and Dark. They use Special Attack against Special Defense.
- Status moves deal no ordinary damage and follow their own effects.

A damaging move matching either of the attacker's types gets a 1.5x same-type bonus. Super-effective and resisted type multipliers are 2x and 0.5x per defending type. Immunity is 0x. Critical hits normally double damage and ignore some unfavorable stat-stage effects.

## Use the Generation III type chart

The table lists attacking relationships that differ from neutral. Apply both columns of a dual-type defender. These games have no Fairy type, and Steel resists Ghost and Dark.

| Attack | Super effective against | Not very effective against | No effect against |
|---|---|---|---|
| Normal | | Rock, Steel | Ghost |
| Fire | Grass, Ice, Bug, Steel | Fire, Water, Rock, Dragon | |
| Water | Fire, Ground, Rock | Water, Grass, Dragon | |
| Electric | Water, Flying | Electric, Grass, Dragon | Ground |
| Grass | Water, Ground, Rock | Fire, Grass, Poison, Flying, Bug, Dragon, Steel | |
| Ice | Grass, Ground, Flying, Dragon | Fire, Water, Ice, Steel | |
| Fighting | Normal, Ice, Rock, Dark, Steel | Poison, Flying, Psychic, Bug | Ghost |
| Poison | Grass | Poison, Ground, Rock, Ghost | Steel |
| Ground | Fire, Electric, Poison, Rock, Steel | Grass, Bug | Flying |
| Flying | Grass, Fighting, Bug | Electric, Rock, Steel | |
| Psychic | Fighting, Poison | Psychic, Steel | Dark |
| Bug | Grass, Psychic, Dark | Fire, Fighting, Poison, Flying, Ghost, Steel | |
| Rock | Fire, Ice, Flying, Bug | Fighting, Ground, Steel | |
| Ghost | Psychic, Ghost | Dark, Steel | Normal |
| Dragon | Dragon | Steel | |
| Dark | Psychic, Ghost | Fighting, Dark, Steel | |
| Steel | Ice, Rock | Fire, Water, Electric, Steel | |

## Manage status and turn risk

One major status problem can occupy the status slot:

- `SLP`: cannot act until waking. Sleep also makes a wild Pokemon easier to catch.
- `PSN`: loses HP each turn and also loses 1 HP every five overworld steps. It can faint outside battle.
- `TOXIC`: damage grows each battle turn. Outside battle it also causes the walking damage associated with poison.
- `PAR`: has a chance to prevent action and reduces Speed to one quarter.
- `BRN`: loses one eighth of maximum HP per turn and halves ordinary physical damage unless an effect overrides it.
- `FRZ`: cannot act until thawing. Freeze also gives the strongest capture bonus alongside sleep.
- `FNT`: HP is zero and the Pokemon cannot battle.

Confusion, flinching, trapping, Leech Seed, and stat changes are temporary battle conditions rather than the major status slot. Switching usually clears confusion and stat stages, but not major status.

Use medicine from `BAG` or switch through `POKEMON`. Item use and switching normally consume the turn. If every party member faints, the player blacks out, loses money, and returns to the last healing point.

## Switch Pokemon

Choose `POKEMON`, inspect party HP and status, then select a healthy member and `SHIFT` or its visible equivalent. A voluntary switch usually gives the opponent a free attack. Switch when the replacement can survive the incoming move, the active Pokemon cannot make progress, or preserving it matters more than the turn.

In Shift battle style, after an opposing Trainer Pokemon faints, the game names the next Pokemon and offers a free switch. In Set style it does not.

Double Battles ask for a target after moves that can choose one. Inspect which Pokemon is highlighted before confirming. Some moves hit both opponents or everyone and skip a target choice.

## Run from a battle

`RUN` works only in wild battles and can fail, usually when the active Pokemon is slower. Trainer battles reject it. Trapping moves or abilities can also prevent escape. A Poke Doll escapes most ordinary wild encounters without a speed check.

If escape matters and the first attempt fails, reassess HP before repeating. Switching to a faster Pokemon can help but costs a turn.

## Catch a wild Pokemon

Only wild Pokemon can be caught. A Trainer blocks thrown Poke Balls.

1. Confirm that Poke Balls are available and the opponent is the intended species.
2. Lower its HP without fainting it. Lower HP raises the catch chance.
3. Apply sleep or freeze when practical. They double the catch value in both games. Poison, burn, and paralysis provide a smaller 1.5x bonus, but poison and burn can faint the target between throws.
4. Choose `BAG`, open the Poke Balls section, select a suitable ball, and use it. Throwing consumes the turn and one ball even on failure.
5. After a catch, decide whether to nickname it. With six Pokemon already in the party, the catch goes directly to a PC Box.

Use better balls for rare or hard-to-catch targets. Net Ball is strong on Water or Bug types, Repeat Ball on a species already caught, Nest Ball on lower-level targets, and Timer Ball after a long battle. The Master Ball cannot fail under ordinary conditions, and only one is normally available.

## Handle Safari Game encounters

Safari encounters replace the normal party commands. The player cannot attack or use ordinary Bag items. The visible choices revolve around throwing a Safari Ball, using bait or a rock, or running. Bait and rocks trade catch chance against the chance that the Pokemon flees. Each encounter and the supply of Safari Balls are limited, so inspect the special command screen every turn and choose according to whether the immediate goal favors catching, conserving balls, or leaving.
