---
name: play-pokemon-firered-leafgreen
description: Play Pokemon FireRed or LeafGreen through an emulator, a physical console, remote controls, or another visual game interface. Use when starting or continuing a save, navigating, using menus, battling, catching Pokemon, managing the party or inventory, or making general progress. This is a general play guide, not a route-by-route walkthrough.
---

# Play Pokemon FireRed and LeafGreen

This skill assumes that you can observe the game display and send logical Game Boy Advance inputs. The control system can be an emulator API, physical buttons, robotic actuators, a remote-control tool, or another interface. First map that system to Up, Right, Down, Left, A, B, Start, Select, L, and R.

This guide applies to both FireRed and LeafGreen. They share their controls, menus, battle system, progression structure, and most content. Version-exclusive Pokemon and some encounter tables differ. The guide describes the English releases. Match visible labels and screen structure when another language is in use. The original Game Boy Advance releases and later ports share the core game, but a port may map its controller differently.

## Route to the needed guide

Read the references needed for the current screen or decision.

- For controller mapping, title and Continue screens, dialogue, naming, tile movement, or visual uncertainty, read [controls and navigation](references/controls-and-navigation.md).
- For the Start Menu, party screen, Bag, Pokedex, Pokemon Center, PC, Mart, Save, or Options, read [menus and facilities](references/menus-and-facilities.md).
- For a battle turn, move choice, type matchup, status problem, switching, running, catching, or Safari Game encounter, read [battles and catching](references/battles-and-catching.md).
- For party composition, move learning, TMs, HMs, held items, evolution, experience, healing supplies, or scarce items, read [party, moves, and items](references/party-moves-and-items.md).
- For version differences, badges, field moves, roadblocks, exploration, traded-Pokemon obedience, blacking out, or deciding what kind of objective comes next, read [progression and exploration](references/progression-and-exploration.md).
- For provenance or when a claim needs checking against the game implementation, read [source notes](references/source-notes.md).

## Play from the current screen

1. Observe the current frame before sending input.
2. Identify the screen, visible cursor or facing direction, location if known, and the immediate objective. If any detail is uncertain, obtain a clearer view before acting.
3. Load the topic reference for the current action.
4. Send one logical GBA input or a short sequence. Use single presses around menus, doors, ledges, dialogue choices, and unknown terrain. Use short holds across a clear corridor or known open ground.
5. Observe the game after a cursor move, dialogue branch, map transition, encounter, or battle turn. Re-plan from the new state.
6. Keep a compact game-state note: current location and screen, objective, party condition, important status problems, badge count, notable resources, and whether progress has been saved.

Repeated input is unreliable when the screen state is uncertain. A missed animation frame, text prompt, or cursor can make the same button choose a different action.

## Recognize lasting game actions

Most movement, routine battles, healing, and menu navigation are reversible. These actions have lasting or costly game effects:

- Saving a New Game replaces the previous adventure's single save.
- Soft reset discards progress made since the last save.
- A starter, fossil, one-time gift, or mutually exclusive reward may exclude another choice.
- The Master Ball, TMs, many move tutors, and some evolution items are single-use or scarce.
- Learning a fifth move replaces an existing move; HM moves need the Move Deleter before they can be forgotten normally.
- Releasing a Pokemon permanently removes it after confirmation.
- Trades and some evolutions change Pokemon ownership or form, while purchases and sales change limited money and inventory.

Use the relevant topic guide to inspect the exact game consequence before confirming one of these actions.

## Save and resume

Choose `SAVE` from the Start Menu, confirm `YES`, and wait for the save-complete message. The Quest Log may replay recent events after `CONTINUE`; B exits the recap and returns to live play. A short state note with the location, objective, party condition, and save status makes later continuation easier.
