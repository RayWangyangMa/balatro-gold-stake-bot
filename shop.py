"""Shop advisor: Monte-Carlo value of each shop/pack joker and planet against the current deck.

For N random 8-card hands from the full deck, take the best single play (score.py, exact jokers),
average it, and compare: current setup vs. with each candidate (replacing the weakest sellable joker
when slots are full). Also shows each owned joker's contribution, rent/perishable costs, interest,
and how many hands the next blinds need.

  python bb.py shop            (live)
  python shop.py fixture.json  (offline)
"""
import copy, itertools, json, random, sys
import score as S
import tiers

PLANET = {"c_pluto": "High Card", "c_mercury": "Pair", "c_uranus": "Two Pair", "c_venus": "Three of a Kind",
          "c_saturn": "Straight", "c_jupiter": "Flush", "c_earth": "Full House", "c_mars": "Four of a Kind",
          "c_neptune": "Straight Flush", "c_planet_x": "Five of a Kind", "c_ceres": "Flush House", "c_eris": "Flush Five"}
PLANET_INC = {"High Card": (10, 1), "Pair": (15, 1), "Two Pair": (20, 1), "Three of a Kind": (20, 2),
              "Straight": (30, 3), "Flush": (15, 2), "Full House": (25, 2), "Four of a Kind": (30, 3),
              "Straight Flush": (40, 4), "Five of a Kind": (35, 3), "Flush House": (40, 4), "Flush Five": (50, 3)}
GOLD_BASE = [300, 1000, 3200, 9000, 25000, 60000, 110000, 200000]
XLIKE = S.CUR_X | set(S.HANDX) | {"j_card_sharp", "j_acrobat", "j_blackboard", "j_flower_pot", "j_seeing_double",
                                  "j_drivers_license", "j_stencil", "j_baron", "j_triboulet", "j_ancient",
                                  "j_photograph"}

CARD_MODELED = set(S.SUITJ) | {"j_fibonacci", "j_scary_face", "j_smiley", "j_even_steven", "j_odd_todd", "j_scholar",
    "j_walkie_talkie", "j_arrowhead", "j_onyx_agate", "j_triboulet", "j_photograph", "j_ancient", "j_sock_and_buskin",
    "j_hanging_chad", "j_hack", "j_dusk", "j_selzer", "j_splash", "j_pareidolia", "j_four_fingers", "j_shortcut",
    "j_mime", "j_baron", "j_shoot_the_moon", "j_raised_fist"}
UNMODELED = S.PASSIVE - CARD_MODELED
# anti-synergy pairs (JackPotts rule bot): buying one while owning the other wastes it
ANTI = {("j_banner", "j_mystic_summit"), ("j_stencil", "j_abstract"), ("j_stencil", "j_riff_raff"),
        ("j_vampire", "j_glass"), ("j_vampire", "j_lucky_cat"), ("j_oops", "j_glass"), ("j_oops", "j_cavendish"),
        ("j_oops", "j_gros_michel"), ("j_obelisk", "j_supernova"), ("j_ceremonial", "j_madness"),
        ("j_banner", "j_hit_the_road"), ("j_banner", "j_castle"), ("j_banner", "j_yorick")}
def anti(k, owned):
    return [o for o in owned if (k, o) in ANTI or (o, k) in ANTI]

def mods(c):
    m = c.get("modifier") or {}
    return m if isinstance(m, dict) else {}

def place(jokers, cand):
    """insert cand: additive jokers left of all X-mult jokers, X-mult at the end; blueprint tried everywhere"""
    if cand["key"] in ("j_blueprint", "j_brainstorm"):
        return [jokers[:i] + [cand] + jokers[i:] for i in range(len(jokers) + 1)]
    if cand["key"] in XLIKE: return [jokers + [cand]]
    i = next((i for i, j in enumerate(jokers) if j["key"] in XLIKE), len(jokers))
    while i > 0 and jokers[i - 1]["key"] in ("j_blueprint", "j_brainstorm"): i -= 1  # don't split Blueprint from its target
    return [jokers[:i] + [cand] + jokers[i:]]

class Evaluator:
    def __init__(self, d, n=60, seed=7, hand_size=None):
        self.d = copy.deepcopy(d)
        for h in (self.d.get("hands") or {}).values(): h["played_this_round"] = 1  # Card Sharp: assume repeat type
        self.d["round"] = dict(self.d.get("round") or {}, hands_left=3)
        for b in (self.d.get("blinds") or {}).values():
            if b.get("status") == "CURRENT": b["status"] = "X"
        deck = [S.pc(c) for c in (d.get("cards") or {}).get("cards", [])]
        hs = hand_size or (d.get("hand") or {}).get("limit") or 8
        rng = random.Random(seed)
        self.samples = [rng.sample(deck, min(hs, len(deck))) for _ in range(n)] if deck else []
        self.cache = {}; self.dist = {}

    def mean(self, jokers, hands=None):
        key = (tuple(j.get("id", j["key"]) for j in jokers), json.dumps(hands, sort_keys=True) if hands else "")
        if key in self.cache: return self.cache[key]
        d = dict(self.d); d["jokers"] = dict(self.d.get("jokers") or {}, cards=jokers, count=len(jokers))
        if hands: d["hands"] = hands
        keys = {j["key"] for j in jokers}
        if "j_mystic_summit" in keys and "j_banner" not in keys:  # I burn all discards first
            d = dict(d, round=dict(d["round"], discards_left=0))
        m, t = self._raw(d); self.dist[key] = self._last
        if any(j["key"] in ("j_acrobat", "j_dusk") for j in jokers):
            # 1 of 4 hands is the last hand (Acrobat X3 / Dusk retrigger)
            m1, _ = self._raw(dict(d, round=dict(d["round"], hands_left=1)))
            m = (3 * m + m1) / 4
        self.cache[key] = (m, t)
        return m, t

    def _raw(self, d):
        tot = 0.0; types = {}; self._last = []
        for hand in self.samples:
            best = (0.0, "")
            for k in range(1, min(5, len(hand)) + 1):
                for combo in itertools.combinations(range(len(hand)), k):
                    played = [hand[i] for i in combo]; held = [hand[i] for i in range(len(hand)) if i not in combo]
                    t, _, _, name, _ = S.score(d, played, held)
                    if t > best[0]: best = (t, name)
            tot += best[0]; types[best[1]] = types.get(best[1], 0) + 1; self._last.append(best[0])
        return tot / max(1, len(self.samples)), max(types, key=types.get) if types else ""

def interest(money, d):
    cap = 5 + 5 * ("v_seed_money" in (d.get("used_vouchers") or {})) + 10 * ("v_money_tree" in (d.get("used_vouchers") or {}))
    return max(0, min(int(money) // 5, cap))

def next_targets(d):
    order = ["small", "big", "boss"]; b = d.get("blinds") or {}
    return [(k, b[k].get("name"), b[k].get("score", 0)) for k in order if k in b and b[k].get("status") not in ("DEFEATED", "SKIPPED")]

def advise(d, n=60, out=print):
    ev = Evaluator(d, n=n)
    if not ev.samples: out("-- shop advisor: no deck info"); return
    J = list((d.get("jokers") or {}).get("cards", []))
    limit = (d.get("jokers") or {}).get("limit", 5)
    base, btype = ev.mean(J)
    money = d.get("money") or 0
    out(f"== 商店顾问 (MC {len(ev.samples)} 手, 每手取最佳出法, 默认重复牌型) ==")
    out(f"   当前平均每手 {base:,.0f}（最常见牌型 {btype}）")
    for k, name, sc in next_targets(d):
        out(f"   下一个 {k} {name} {sc:,} → 约需 {sc / base if base else 99:.1f} 手")
    dist = sorted(next(iter(ev.dist.values()), []))
    for k, name, sc in next_targets(d):
        if name == "The Needle" and dist:
            p = sum(x >= sc for x in dist) / len(dist)
            out(f"   ⚠ The Needle 只有 1 手：随机 8 张一手 ≥{sc:,} 的概率 {p:.0%}（不含弃牌找牌），最高 {dist[-1]:,.0f}，90 分位 {dist[int(len(dist) * .9)]:,.0f}")
            if p < 0.3: out("     → 现在就要买单手爆发（X 倍率/行星/Mult·Glass 牌），Misprint 这种随机倍率不可靠；有 Director's Cut 就换掉它")
    ante = d.get("ante_num") or 1
    if ante < 8: out(f"   参考：底注 8 Boss {GOLD_BASE[7] * 2:,} → 现在需要 {GOLD_BASE[7] * 2 / base if base else 99:.0f} 手（目标 ≤4）")
    need8 = GOLD_BASE[7] * 2 / base if base else 99
    money = d.get("money") or 0
    if ante >= 5 and need8 > 5:
        floor = {5: 25, 6: 10, 7: 5}.get(ante, 0)
        if money > floor:
            out(f"   ⚠ 钱该花了：底注 8 Boss 还要 {need8:.0f} 手，存利息没用。刷新/买包直到剩 ${floor}（第 16 局带 $50 死在终局 Boss）")
    # owned contribution
    contrib = []
    for i, j in enumerate(J):
        m, _ = ev.mean(J[:i] + J[i + 1:])
        contrib.append((base - m, i, j))
    rent_total = sum(3 for j in J if mods(j).get("rental"))
    out(f"-- 已有小丑贡献（去掉后每手少多少）  租金合计 ${rent_total}/回合")
    for delta, i, j in contrib:
        md = mods(j); tier, flags, note = tiers.get(j["key"])
        tags = " ".join(x for x in [f"永恒" if md.get("eternal") else "", f"租赁" if md.get("rental") else "",
                                     f"易腐剩{md['perishable']}" if md.get("perishable") else "",
                                     "失效" if (j.get("state") or {}).get("debuff") else ""] if x)
        out(f"   [{i}] {j.get('label'):18s} {delta:>+10,.0f} ({delta / base * 100 if base else 0:+.0f}%) 级{tier} {tags}")
    sellable = [(delta, i) for delta, i, j in contrib if not mods(j).get("eternal")]
    weakest = min(sellable)[1] if sellable else None
    # candidates
    cands = []
    for src in ("shop", "pack"):
        for idx, c in enumerate((d.get(src) or {}).get("cards", [])):
            cost = 0 if src == "pack" else (c.get("cost") or {}).get("buy", 0)
            if c.get("set") == "JOKER": cands.append((src, idx, c, cost))
            elif c.get("key") in PLANET: cands.append((src, idx, c, cost))
    if not cands: out("-- 商店/包里没有小丑或星球"); return
    out(f"-- 候选（现金 ${money}，利息 ${interest(money, d)}/回合）")
    for src, idx, c, cost in cands:
        k = c["key"]; md = mods(c); tier, flags, note = tiers.get(k); line = ""; repl = ""; refund = 0
        if k in PLANET:
            hands = copy.deepcopy(ev.d["hands"]); hn = PLANET[k]; a, b = PLANET_INC[hn]
            hands[hn]["chips"] += a; hands[hn]["mult"] += b
            JP = copy.deepcopy(J)
            for j in JP:  # Constellation gains X0.1 per planet used
                if j["key"] == "j_constellation":
                    v = j.setdefault("value", {}); e = v.get("effect") or ""; x = S.cur(e, 1.0)
                    v["effect"] = f"当前为X{x + 0.1:.2f}"; j["id"] = f"{j.get('id', 'c')}+p"
            new, _ = ev.mean(JP, hands); tier, note = "-", f"升级 {hn}" + ("，Constellation +X0.1" if JP != J else "")
        else:
            cand = dict(c); cand["id"] = f"cand{src}{idx}"
            pool = J
            full = len(J) >= limit and md.get("edition") != "NEGATIVE"
            if full:
                if weakest is None: out(f"   [{src} {idx}] {c.get('label')}: 小丑位满且全是永恒，买不了"); continue
                pool = J[:weakest] + J[weakest + 1:]; repl = f"（替换 [{weakest}] {J[weakest].get('label')}）"
                refund = (J[weakest].get("cost") or {}).get("sell", 0)
            new = max(ev.mean(p)[0] for p in place(pool, cand))
        gain = new - base; pct = gain / base * 100 if base else 0
        after = money + refund - cost
        floor = -20 if any(j["key"] == "j_credit_card" for j in J) and not (repl and J[weakest]["key"] == "j_credit_card") else 0
        warn = []
        if refund: warn.append(f"卖掉被替换的 +${refund}")
        if floor <= after < 0: warn.append(f"要负债 ${-after}（Credit Card）"); after_ok = True
        else: after_ok = after >= 0
        if md.get("rental"): warn.append("租赁 -$3/回合" + ("，已有租赁！" if rent_total else ""))
        if md.get("perishable"): warn.append(f"易腐 {md['perishable']} 回合")
        if md.get("eternal"): warn.append("永恒（卖不掉）")
        if k in UNMODELED or (k not in PLANET and k in S.score(dict(ev.d, jokers={"cards": [c]}), ev.samples[0][:1], [])[4]):
            warn.append("效果未建模，看分级")
        if "grow" in flags: warn.append("成长型，现值偏低")
        if k not in PLANET:
            bad = anti(k, [j["key"] for j in J])
            if bad: warn.append("和已有 " + ",".join(bad) + " 冲突")
            if repl:
                rc = next(dl for dl, i, j in contrib if i == weakest)
                if base and rc / base > 0.15: warn.append(f"被替换的是核心小丑（贡献 {rc / base * 100:.0f}%）" + ("，其余全是永恒" if len(sellable) == 1 else ""))
        if not after_ok: warn.append("钱不够")
        elif interest(after, d) < interest(money, d): warn.append(f"利息 -${interest(money, d) - interest(after, d)}/回合")
        # verdict
        if not after_ok: v = "买不起"
        elif tier == "X": v = "别买"
        elif md.get("eternal") and md.get("rental"): v = "别买"
        elif md.get("rental") and rent_total: v = "别买" if pct < 40 else "考虑"
        elif md.get("rental") and after < 5: v = "考虑"; warn.append("钱 <$5，租金会把钱扣成负数（第 13 局死因）")
        elif pct >= 25 or (k in PLANET and pct >= 8) or (tier == "S" and (pct > 3 or "grow" in flags or any("未建模" in w for w in warn))): v = "买"
        elif pct >= 10 or (tier == "A" and "grow" in flags): v = "考虑"
        else: v = "跳过"
        out(f"   [{src} {idx}] {c.get('label'):18s} ${cost:<3} {new:>10,.0f}/手 {gain:>+9,.0f} ({pct:+.0f}%) 级{tier} → {v}{repl}")
        out(f"            {note}{'；' + '；'.join(warn) if warn else ''}")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    advise(json.load(open(sys.argv[1], encoding="utf-8")), n=int(sys.argv[2]) if len(sys.argv) > 2 else 60)
