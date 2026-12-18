# Source notes

These sources support maintenance and fact checking. The gameplay references summarize them rather than copying a walkthrough.

## Game implementation

The primary technical source is pret's [Pokemon FireRed and LeafGreen decompilation](https://github.com/pret/pokefirered) at commit [`c75f352304d529f6ba92d4f74b9cf8b5c3810788`](https://github.com/pret/pokefirered/tree/c75f352304d529f6ba92d4f74b9cf8b5c3810788), dated August 3, 2026. Despite the repository name, its build targets and version conditionals cover both games, their revisions, and their Switch releases.

- [start_menu.c](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/src/start_menu.c) defines the normal, Safari, link, and Union Room Start Menu entries.
- [option_menu.c](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/src/option_menu.c) and [help_system.inc](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/data/text/help_system.inc) define Options, Button Modes, TM and HM behavior, status explanations, PC operations, and the game's own general instructions.
- [field_control_avatar.c](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/src/field_control_avatar.c) and [field_player_avatar.c](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/src/field_player_avatar.c) define field interaction, Start and Select actions, running, encounters, poison steps, water interaction, and map transitions.
- [battle_main.c](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/src/battle_main.c), [battle_script_commands.c](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/src/battle_script_commands.c), [battle_util.c](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/src/battle_util.c), and [pokemon.c](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/src/pokemon.c) define the type chart, type-based damage categories, same-type bonus, status effects, catching, turn order, obedience, and damage rules.
- [party_menu.c](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/src/party_menu.c), [field_moves.inc](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/data/scripts/field_moves.inc), and [surf.inc](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/data/scripts/surf.inc) define field-move use and badge gates.
- [pokemon_storage_system_menu.c](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/src/pokemon_storage_system_menu.c) and [pokemon_storage_system_data.c](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/src/pokemon_storage_system_data.c) define Box operations and controls.
- [main.c](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/src/main.c), [main_menu.c](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/src/main_menu.c), and [quest_log.c](https://github.com/pret/pokefirered/blob/c75f352304d529f6ba92d4f74b9cf8b5c3810788/src/quest_log.c) define soft reset, Continue, and Quest Log skipping.

The decompilation matches the original English Game Boy Advance ROMs for both versions. Treat new Switch-only behavior as a separate layer.

## Publisher material

- Nintendo's 2026 [Pokemon FireRed](https://www.nintendo.com/us/store/products/english-pokemon-firered-version-switch/) and [Pokemon LeafGreen](https://www.nintendo.com/us/store/products/english-pokemon-leafgreen-version-switch/) product pages confirm both native Switch releases, Switch 2 compatibility, local wireless support, and added access to original event encounters. They also note future Pokemon HOME support.
- Nintendo's original Japanese [FireRed and LeafGreen support page](https://www.nintendo.co.jp/n08/bprj/support/index.html) documents the context-sensitive Help System, Teachy TV, readable text, and Quest Log recap.
- The publisher-produced [Pokemon FireRed instruction booklet scan](https://www.videogamemanual.com/gba/Pokemon%20-%20FireRed%20Version%20%28USA%29.pdf) covers basic controls, menus, facilities, battles, catching, and saving. The scan is hosted by a third-party manual archive.

## Switch controller mapping

Nintendo's product pages do not publish a full button table. Current Switch mapping details are corroborated by the current [Game8 port-differences reference](https://game8.co/games/Pokemon-FireRed-LeafGreen/archives/584804) and player reports. In the normal Switch mappings, X and Plus act as logical Start, while Y and Minus act as logical Select. The Switch-specific `L=A` mode also moves directional control to analog sticks and reassigns D-pad directions as actions.

Because the Switch wrapper can be updated and system remapping can override defaults, the playing agent should verify button behavior on a harmless menu whenever the observed response differs from the guide.

## Validate after editing

Run `python3 scripts/validate.py` from the skill directory. It checks the frontmatter, UI prompt, local Markdown links, reference routing, standalone packaging, and leftover scaffold markers.
