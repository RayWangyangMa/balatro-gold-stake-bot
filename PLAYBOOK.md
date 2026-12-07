# Balatro Gold Stake Playbook (read top to bottom before every run)

Written for an AI agent (or a human) playing Balatro through the BalatroBot API. Sources: community Gold Stake guides (nekoni, gendovr, balatrowiki), the JackPotts rule bot (3.7–14% wins at White stake), the Astra GPT bot (two Black/Gold wins), BalatroBench, and our own 19 Gold Stake runs (1 win). Chinese original: [PLAYBOOK.zh.md](PLAYBOOK.zh.md). Raw per-run lessons: [RUNLOG.zh.md](RUNLOG.zh.md).

## 0. Tools (use them every step, never do mental math)
| When | Command | What to read |
|---|---|---|
| Any time | `python bb.py gamestate` | While playing, `best plays (with jokers)` is the exact score per candidate; `⚠ BOSS` lines list the boss constraint (illegal plays are scored 0) |
| Shop / open pack | printed automatically | avg score per hand, hands needed for the next blinds and for the ante 8 boss, each owned joker's contribution, every candidate → buy / consider / skip / don't buy, conflict and core-replacement warnings |
| Want to reroll | `python bb.py rollfor <floor$> [max]` | rerolls until the advisor says buy, a Negative/Polychrome joker appears, or money would drop below the floor |
| Hypothetical hand | `python bb.py sim "H_K S_K \| C_2"` | played \| held |
| More precision | `python bb.py shop 200` | 200-hand Monte Carlo |
- Send `buy` / `sell` / `use` / `skip` / `play` / `discard` one at a time, never chained. Re-read the hand before every consecutive play/discard: indices change.
- Never run a mutating call as a "check".
- Advisor blind spots: it never discards (absolute numbers are low; use them for comparison), economy/generator jokers score 0 (read the tier note), scaling jokers are valued at their current size.

## 1. Run start
- Deck: Blue (+1 hand) > Red (+1 discard) > Abandoned (no face cards, so Baron/Photograph are dead).

## 2. Every ante, at blind select
1. Read all three tags and the boss. The boss decides what this ante's shops must buy (§6). With Director's Cut, use `reroll_boss` on Ox / Eye / Mouth / Needle / Violet Vessel / Wall if you can't handle it.
2. **Small blind (pays $0 at Gold): skip it for a good tag**: Investment ($25), Economy, Coupon, Negative / Polychrome / Holo / Foil, Rare / Uncommon, Charm / Meteor (main hand) / Ethereal, Voucher, Skip (late), Handy / Garbage. Boss Tag: case by case.
   - Don't skip when an engine grows per blind selected (Marble + Hologram), when you have no scoring joker yet (ante 1–2), or when skipping leaves you short for the boss.
3. **Big blind: play it by default** (money + a shop). Skip only with ≥ $10 and a money/Throwback tag. **Never skip the ante 8 big blind for money**: there is no shop before the final boss.
4. After a skip, read `gamestate` to confirm the tag landed (the patched `skip` waits for it).

## 3. Shop
**Money floors** (interest is $1 per $5, capped at $5):
| Ante | Normal | Advisor shows "ante 8 boss > 5 hands" (⚠ spend it) |
|---|---|---|
| 1–2 | keep nothing; buy the first scoring joker | – |
| 3–4 | $25 (break it only for a scoring joker you need to survive) | $15 |
| 5 | $25 | $25, reroll the rest |
| 6 | – | $10 |
| 7 | – | $5 |
| 8 | – | $0, spend everything |
- After a reroll you must still afford a normal joker ($5).
- At most 1 rental at a time; no rentals below $5. Eternal only for run-long cores (X mult / engines). A weak eternal is a permanently dead slot. Eternal + rental: almost never.
- Perishable X mult: have its replacement one ante before it expires.
- Selling then rebuying loses half the price.

**What to buy, in priority order**
1. Ante 1–2: any non-rental +mult (Jolly, Zany, Joker, Greedy family, Half, Abstract, Misprint, Ride the Bus, Green, Supernova) plus one economy joker.
2. Ante 3–5: **X mult**. Easy-to-enable ones: Card Sharp (single hand type), Hologram (with Marble / standard packs / DNA), Cavendish, Constellation (with planets), Steel Joker, Throwback (tag skipping), Madness (with eternals), Ramen, Acrobat, Duo / Trio / Family / Order / Tribe (main hand), Blueprint, Baron (+ Mime + Steel Kings), Campfire, Obelisk.
3. From ante 5, "ante 8 boss needs > 10 hands" means no X mult: spend all money on rerolls looking for S tier.
4. From ante 7 keep a slot for the final boss: Luchador / Chicot / Director's Cut.
5. All planets into the main hand; Celestial packs, Telescope; Black Hole first.
6. Vouchers: Grabber / Nacho Tong > Paint Brush > Wasteful > Clearance Sale (before ante 6) > Telescope > Overstock > Reroll Surplus > Director's Cut (late) > Seed Money. Skip Petroglyph / Magic Trick / Blank.
7. Tarots: Hermit (double money up to $20), Temperance (with high sell values), Fool (copies the last planet), Justice (Glass), Death / Strength. Never Wheel of Fortune.
8. Spectrals: Ectoplasm / Ankh / Hex / Wraith situationally; never Sigil / Ouija.
- **Conflicting pairs** (the advisor flags them): Banner × Mystic Summit / Hit the Road / Castle / Yorick (discard scalers), Stencil × Abstract / Riff-Raff, Vampire × Glass / Lucky Cat, Oops × Glass / Cavendish / Gros Michel, Obelisk × Supernova, Ceremonial × Madness.
- **Traps**: Photograph only multiplies base mult in a +mult build; Gros Michel dies 1 in 6.

**Joker order**: +chips → +mult → X mult, left to right. Blueprint goes left of its target. After Ceremonial Dagger eats Egg, move it to the far right immediately.

## 4. Playing hands
- Commit to one main hand type (planets and jokers all on it); keep a second type for bosses. Card Sharp: open every round with the main type.
- "Hidden discard": play the main hand plus 2–3 junk cards to cycle the deck.
- Acrobat / Dusk: compute the ×3 last hand first, then back out how much the earlier hands must score.
- If fewer cards still win, play fewer.
- Losing round: Mr. Bones needs ≥ 25%; with Luchador, play one boss hand first and sell only once the projection can't clear.

## 5. Gold Stake blind targets (small / big / boss)
| Ante | Small | Big | Boss (2x) | The Wall (4x) |
|---|---|---|---|---|
| 1 | 300 | 450 | 600 | – |
| 2 | 1,000 | 1,500 | 2,000 | 4,000 |
| 3 | 3,200 | 4,800 | 6,400 | 12,800 |
| 4 | 9,000 | 13,500 | 18,000 | 36,000 |
| 5 | 25,000 | 37,500 | 50,000 | 100,000 |
| 6 | 60,000 | 90,000 | 120,000 | 240,000 |
| 7 | 110,000 | 165,000 | 220,000 | 440,000 |
| 8 | 200,000 | 300,000 | 400,000 | Violet Vessel 1,200,000 |

## 6. Bosses (the advisor warns during play; this table is shop-time preparation)
| Boss | Prepare / play |
|---|---|
| The Needle (1 hand) | On entering the ante read the advisor's "one hand ≥ target" probability. Below 30%, spend both shops on one-hand burst (X mult, Mult/Glass cards, main-hand planets); random mult like Misprint is unreliable. Use every discard to dig (our run 19 died here) |
| The Eye (no repeated hand type) | Plan N hands of N different types, weakest first, strongest last |
| The Mouth (one hand type) | Before the first hand pick the type you can repeat all round; with stones / Raised Fist that is High Card; Card Sharp loves it |
| The Psychic (must play 5) | Pair builds carry 3 kickers |
| The Ox (most-played type sets money to $0) | Spend money before the boss, or play a second type / single cards |
| The Tooth (−$1 per card) | Bank money, play few cards |
| The Arm (hand level −1) | Pad with a second type, save the main type for the killing hand |
| The Flint (base halved) | Rely on jokers |
| The Wall (4x) | Enter with a ×1.8 margin |
| The Hook (discards 2 per hand) | Play big hands first |
| The Serpent (draw 3) | ≤ 3 cards per action |
| The Water (0 discards) / Manacle (−1 hand size) | Play normally |
| Plant / Club / Goad / Window / Head / Pillar | Check DEBUFF flags; don't rely on one suit / faces |
| House / Wheel / Fish / Mark | Face-down cards: play the visible ones first |
| Verdant Leaf | Keep a cheap sellable joker and sell it immediately |
| Crimson Heart | Don't depend on a single core; plan for the worst case |
| Cerulean Bell | The forced card must be in your play |
| Amber Acorn | `rearrange` jokers back after it shuffles them |
| Violet Vessel (6x) | From ante 7 stack X mult plus Luchador / Chicot / Director's Cut |

## 7. Engines that won or came close
- Card Sharp X3 + Hologram + single Pair (our Gold win, Abandoned deck).
- Blueprint + Card Sharp = X9 (watch perishable expiry).
- Marble + Hologram (+ standard packs): X6 by ante 7; pair with Raised Fist (play stones / low cards, hold high ones).
- Throwback + skipping every small blind → X3.25.
- Ceremonial Dagger + Egg → permanent +40 mult (never sell an X mult for it).
- Vagabond while broke (≤ $4) hands out a tarot per hand: High Priestess / Fool feed Constellation.

## 8. API behaviour (fixed by our patches unless noted)
- Fixed: `cash_out` waits for this round's payout row (it used to collect the previous round's total); `cash_out` / `reroll` / `skip` wait for tag effects to land; `sell` / `use` allowed with a pack open; packs opened by tags can be picked/skipped.
- Not fixed: `won` is unreliable (check the profile's wins); after a win call `endless` first or every request hangs.
- After selling Luchador, gamestate still shows the full boss target; the real one is 1/3.
- If the API hangs: close the game gracefully (not kill), restart, `load` a save copy.
