# balatro-gold-stake-bot

An AI agent (Claude, driving the game turn by turn) learning to play **Balatro on Gold Stake** through the [BalatroBot](https://github.com/coder/balatrobot) JSON-RPC mod, and everything it learned along the way:

- **[PLAYBOOK.md](PLAYBOOK.md)**: a one-page Gold Stake checklist: which blinds to skip, money floors per ante, what to buy when, joker conflicts, how to prepare for every boss, engines that worked. ([中文版](PLAYBOOK.zh.md))
- **Exact scorer + shop advisor** (`bb.py`, `score.py`, `shop.py`, `tiers.py`): pure-stdlib Python. Exact with-joker score of every candidate play, boss-legal plays only, and a Monte-Carlo shop advisor that values each joker and planet against your actual deck.
- **BalatroBot patches** (`mod/`): fixes for timing races we found in the API (some of them silently cost money every round).
- **[RUNLOG.zh.md](RUNLOG.zh.md)**: raw lessons from all 19 runs (Chinese).

## Honest results

19 Gold Stake runs, **1 win** (run 7, Abandoned Deck: Card Sharp X3 + Hologram + Pair, then endless to ante 10). Most losses were at antes 5–8 with no real X-mult engine. Two other runs ended at the ante 8 boss (Violet Vessel 362k/400k, Verdant Leaf 259k/400k).

For comparison: the JackPotts rule bot reports 3.7–14% at *White* stake; the Astra GPT bot has two fresh-seed Black/Gold wins; on BalatroBench (Red Deck, White Stake) the best LLM wins 9/15. Gold Stake is hard. Treat this repo as a head start, not a solved game.

## What the tools print

```
$ python bb.py gamestate          # while choosing a hand
   ⚠ BOSS The Psychic：必须出 5 张（不足 5 张 0 分）
-- best plays (with jokers) | still need 50000
   Pair   idx=[0, 1, 2, 3, 4] [D_A H_K D_K D_Q S_9] 165x62.9 = 10378
   ...
$ python bb.py gamestate          # in a shop
== 商店顾问 (MC 100 手, 每手取最佳出法, 默认重复牌型) ==
   当前平均每手 5,740（最常见牌型 Pair）
   下一个 boss The Fish 18,000 → 约需 3.1 手
   参考：底注 8 Boss 400,000 → 现在需要 70 手（目标 ≤4）
-- 已有小丑贡献 ...
-- 候选 ...
   [shop 1] Jupiter  $3   6,246/手  +506 (+9%) → 买
```
The advisor's labels are in Chinese (the game we played ran in Chinese). Roughly: 当前平均每手 = average best score per hand, 约需 N 手 = hands needed, 已有小丑贡献 = owned jokers' contribution, 候选 = candidates, 买 / 考虑 / 跳过 / 别买 = buy / consider / skip / don't buy. Joker value parsing accepts both `当前` and `Currently`, but English UI text is less tested.

## Setup

1. Install [Lovely](https://github.com/ethangreen-dev/lovely-injector) and [Steamodded](https://github.com/Steamodded/smods).
2. Clone BalatroBot into your Mods folder at v1.5.2 and apply our patches:
   ```sh
   git clone https://github.com/coder/balatrobot.git
   cd balatrobot
   git checkout 9052d76f14723293f6c6b2cecaa791a5c4ae68f3   # release 1.5.2
   git apply /path/to/this/repo/mod/balatrobot-local-patches.diff
   ```
   (`mod/endpoints/*.lua` are copies of the three new endpoints already contained in the diff.)
3. Start the game. The API listens on `http://127.0.0.1:12346` (override with `BALATROBOT_URL`).
4. Python 3.10+, no dependencies:
   ```sh
   python bb.py start '{"deck":"BLUE","stake":"GOLD"}'
   python bb.py gamestate
   python bb.py select
   python bb.py play '{"cards":[0,1,2,3,4]}'
   python bb.py cash_out
   python bb.py rollfor 10 4          # reroll until something worth buying, keep >= $10
   python bb.py sim "H_K S_K | C_2"   # score a hypothetical play | held cards
   python shop.py fixtures/run7-ante6-shop.json   # offline advisor on a saved state
   ```
   Any BalatroBot method works as `python bb.py <method> '<json params>'`.

## The BalatroBot patches

| Patch | Why |
|---|---|
| `cash_out` waits for the round-eval "bottom" row | `play` could return on a stale cash-out button from the previous round; cashing out then paid **last round's** total (we lost an Investment Tag's $25 this way, and it quietly drained money in earlier runs) |
| `cash_out` / `reroll` / `skip` wait for triggered tags | tag effects (free/edition shop jokers, Coupon, D6, Meteor/Charm packs, Handy money) land ~1 s later in a delayed event; the API returned the pre-tag state |
| `sell` / `use` allowed with a pack open | the real game allows both |
| `pack` accepts returning to blind select; `buy`/`pack` allow Negative jokers with full slots | tag-opened packs and Negative jokers got stuck |
| `settings.lua`: real frame time, verbose logging off, never writes `settings.jkr` | the mod forced a fixed 1/60 s step (the game stuttered) and overwrote the player's own settings (volume etc.) on every launch |
| `start.lua` nil guard | crash when a profile had never viewed a deck |
| new `endless`, `reroll_boss`, `status` endpoints | close the win overlay (otherwise every request hangs), Director's Cut boss reroll, check that achievements are enabled |

## What we'd do next

- Model discards in the shop advisor's Monte Carlo (it currently plays the best of 8 random cards, so absolute numbers are low).
- Warn about The Needle one ante earlier (the single-hand probability only shows once it is the current ante's boss).
- Economy: almost every loss started with being broke by ante 4. Rentals are the usual culprit.

## Credits

[BalatroBot](https://github.com/coder/balatrobot) (MIT) by coder. Strategy research: JackPotts, Attol8/balatro-ai (Astra), BalatroBench, and the Balatro community's Gold Stake guides. Balatro is © LocalThunk / Playstack; this repo contains no game code or assets.

## License

MIT
