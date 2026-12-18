# Controls and navigation

## Map logical GBA controls

FireRed and LeafGreen use the Game Boy Advance's digital controls. Map the available control system to these logical inputs:

| Logical input | Common use |
|---|---|
| Up, Right, Down, Left | Walk, turn, move a cursor, or change a selected value |
| A | Confirm, interact, and advance text |
| B | Cancel, go back, and run when held with a direction |
| Start | Open the Start Menu |
| Select | Use the registered Key Item and invoke context-specific secondary actions |
| L and R | Open help or change supported pages, according to Button Mode |

A tap means press and release. Hold a button only for continuous movement, running, or another deliberate held action. For a physical actuator, verify that the button returns to its neutral position after release. Test an unknown mapping on the title screen or another harmless menu before using it in play.

On original GBA hardware, robotic controls, and most emulators, map each logical input directly to its matching button. Emulator key names and automation commands vary, so use the emulator's configured bindings as the source of truth.

On the 2026 Nintendo Switch releases, the standard physical mapping is:

| Logical GBA input | Switch control |
|---|---|
| Control Pad | D-pad |
| A | A |
| B | B |
| Start | Plus or X |
| Select | Minus or Y |
| L and R | L and R |

In `HELP` Button Mode, L or R opens the games' context-sensitive Help System. In `LR` mode, L and R change supported Pokedex pages and Bag pockets. On the original GBA releases, `L=A` makes L duplicate A. The Switch releases expand `L=A`: movement moves to the analog sticks, while the D-pad gains action mappings. If D-pad input produces actions instead of movement, use an analog stick to reach Options and restore `HELP` or `LR`.

## Identify the current state

Classify the observed frame before input:

- Title or main menu: look for `CONTINUE`, `NEW GAME`, or `MYSTERY GIFT` and the highlighted panel.
- Quest Log recap: the game replays recent activity after Continue and labels it as the previous adventure.
- Overworld: locate the player sprite, its facing direction, walkable tiles, doors, stairs, NPCs, and text boxes.
- Menu: locate the arrow cursor or red selection before pressing A.
- Battle: look for HP bars and either the four-action menu, move grid, Bag, or party screen.
- Naming screen: look for the character grid, entered name, and `OK`.
- Transition: a fade, door animation, battle swirl, or blank frame means wait and observe again.

A coarse view is usually enough for layout. Obtain a closer or higher-resolution view when names, HP, PP, item quantities, or a small cursor matter.

## Start or continue

At the title screen, press A or Start once, then inspect the main menu.

- `CONTINUE` loads the existing save and shows player, badge, Pokedex, and play-time information.
- `NEW GAME` begins the introduction. It does not immediately erase an existing save, but saving the new adventure later replaces that save.
- `MYSTERY GIFT` appears only when enabled and has version-specific communication behavior.

After Continue, press B during the Quest Log recap to end the recap and return to live play. Pressing A skips only the current recap scene.

## Move through the overworld

The world uses a four-direction tile grid.

- Tap one direction to turn or move one tile. A blocked tap may only change facing.
- Face a person, sign, counter, item ball, machine, bookshelf, or suspicious object and press A to interact.
- Walk into doors, cave openings, stairs, and map-edge exits. Confirm the destination after the transition.
- Hold B with a direction to run after receiving the Running Shoes. Some terrain and indoor rules can prevent running.
- Tall grass, caves, and water can start random encounters. Movement sequences through them can be interrupted at any step.
- Ledges are one-way. Inspect the landing side before stepping onto one.
- Moving NPCs can change a clear path between observations. Recheck before a longer sequence.

Use one-tile presses near obstacles. A short sequence is reasonable only when the whole path is visible and every intermediate tile has the same safe outcome.

## Handle text and choices

A advances dialogue and confirms a highlighted response. B also advances ordinary text in many contexts, but cancels or chooses `NO` in others. Use A for known linear dialogue and inspect every choice box before responding.

Text often pauses with a small prompt marker at the lower edge. Wait for the text printer to finish, then press once. Repeated presses can advance into and confirm the next choice before the control system provides another frame.

When talking across a counter, face the clerk or machine and press A. When no interaction starts, first verify facing and distance. Mashing A while moving can talk to or inspect an unintended target.

## Enter names

On a naming screen:

- Move through the character grid with the D-pad.
- Press A to enter the selected character.
- Press B to erase the last character.
- Press Select to switch letter case where supported.
- Move to `OK` and press A to accept.

Player and rival names persist in the save. A Pokemon nickname can be skipped, and most nicknames can later be changed by the Name Rater when the player is the Original Trainer.

## Recover without losing progress

If input appears ignored, observe again. Check for an animation, text-printing delay, modal prompt, lost input focus, disconnected controls, a stuck physical button, or `L=A` Button Mode before retrying.

If the agent is lost in a menu, use B one step at a time and inspect after each press. In the overworld, the Start Menu is a useful state check because it exposes the player name and available systems without changing location.

The logical soft-reset chord is A+B+Start+Select. On the Switch releases, A+B+X+Y and A+B+Plus+Minus can produce it because X/Plus and Y/Minus map to Start and Select. A soft reset immediately discards all progress since the last in-game save.
