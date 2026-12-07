"""Exact-ish Balatro hand scorer driven by BalatroBot gamestate (joker values parsed from UI text).
Deterministic effects only; probabilistic ones (Lucky, Bloodstone, Misprint, Space) are left out => result is a floor.
Jokers without a handler are reported in `unmodeled`."""
import re, itertools

RV = {r: i for i, r in enumerate("23456789TJQKA", 2)}
def chipv(r): return 11 if r == "A" else 10 if r in "TJQK" else int(r)

def pc(c):
    m = c.get("modifier") or {}
    if not isinstance(m, dict): m = {}
    k = c.get("key", "X_X")
    return {"s": k[0], "r": k[2:], "enh": m.get("enhancement"), "ed": m.get("edition"), "seal": m.get("seal"),
            "deb": bool((c.get("state") or {}).get("debuff")), "key": k}

def classify(cs, four_fingers=False, shortcut=False):
    n = len(cs); idx = list(range(n))
    real = [i for i in idx if cs[i]["enh"] != "STONE"]
    stones = [i for i in idx if cs[i]["enh"] == "STONE"]
    by = {}
    for i in real: by.setdefault(cs[i]["r"], []).append(i)
    groups = sorted(by.values(), key=lambda g: (-len(g), -RV[cs[g[0]]["r"]]))
    need = 4 if four_fingers else 5
    flush_idx = None
    for s in "HDCS":
        f = [i for i in real if cs[i]["s"] == s or cs[i]["enh"] == "WILD"]
        if len(f) >= need: flush_idx = f
    straight_idx = None
    if len(by) >= need:
        vals = {}
        for i in real: vals.setdefault(RV[cs[i]["r"]], i)
        if 14 in vals: vals.setdefault(1, vals[14])
        ks = sorted(vals)
        for combo in itertools.combinations(ks, need):
            gaps = [b - a for a, b in zip(combo, combo[1:])]
            if all(g == 1 or (shortcut and g == 2) for g in gaps):
                straight_idx = [i for i in real if RV[cs[i]["r"]] in combo or (1 in combo and cs[i]["r"] == "A")]
    g = [len(x) for x in groups] + [0, 0]
    flush = flush_idx is not None; straight = straight_idx is not None
    if g[0] == 5: name, sc = ("Flush Five" if flush else "Five of a Kind"), real
    elif flush and g[0] == 3 and g[1] == 2: name, sc = "Flush House", real
    elif flush and straight: name, sc = "Straight Flush", sorted(set(flush_idx) | set(straight_idx))
    elif g[0] == 4: name, sc = "Four of a Kind", groups[0]
    elif g[0] == 3 and g[1] == 2: name, sc = "Full House", real
    elif flush: name, sc = "Flush", flush_idx
    elif straight: name, sc = "Straight", straight_idx
    elif g[0] == 3: name, sc = "Three of a Kind", groups[0]
    elif g[0] == 2 and g[1] == 2: name, sc = "Two Pair", groups[0] + groups[1]
    elif g[0] == 2: name, sc = "Pair", groups[0]
    else: name, sc = "High Card", (groups[0][:1] if groups else [])
    return name, sorted(set(sc) | set(stones))

CONTAINS = {
    "pair": {"Pair", "Two Pair", "Three of a Kind", "Full House", "Four of a Kind", "Five of a Kind", "Flush House", "Flush Five"},
    "two pair": {"Two Pair", "Full House", "Flush House"},
    "three": {"Three of a Kind", "Full House", "Four of a Kind", "Five of a Kind", "Flush House", "Flush Five"},
    "four": {"Four of a Kind", "Five of a Kind", "Flush Five"},
    "straight": {"Straight", "Straight Flush"},
    "flush": {"Flush", "Straight Flush", "Flush House", "Flush Five"},
}
def nums(t): return [float(x) for x in re.findall(r"\d+(?:\.\d+)?", t or "")]
def cur(t, default=0.0):
    m = re.search(r"(?:Currently|当前|目前)[^\d]*(\d+(?:\.\d+)?)", t or "")
    if m: return float(m.group(1))
    n = nums(t); return n[0] if n else default

SUITJ = {"j_greedy_joker": "D", "j_lusty_joker": "H", "j_wrathful_joker": "S", "j_gluttenous_joker": "C"}
HANDMULT = {"j_jolly": "pair", "j_zany": "three", "j_mad": "two pair", "j_crazy": "straight", "j_droll": "flush"}
HANDCHIP = {"j_sly": "pair", "j_wily": "three", "j_clever": "two pair", "j_devious": "straight", "j_crafty": "flush"}
HANDX = {"j_duo": "pair", "j_trio": "three", "j_family": "four", "j_order": "straight", "j_tribe": "flush"}
CUR_MULT = {"j_ceremonial", "j_red_card", "j_erosion", "j_fortune_teller", "j_flash", "j_popcorn", "j_swashbuckler",
            "j_gros_michel", "j_joker", "j_bootstraps", "j_abstract"}
CUR_CHIPS = {"j_ice_cream", "j_blue_joker", "j_stone", "j_bull", "j_castle", "j_wee", "j_stuntman"}
CUR_X = {"j_steel_joker", "j_constellation", "j_madness", "j_vampire", "j_hologram", "j_obelisk", "j_lucky_cat",
         "j_ramen", "j_campfire", "j_throwback", "j_glass", "j_cavendish", "j_caino", "j_yorick", "j_hit_the_road"}
PASSIVE = {"j_four_fingers", "j_shortcut", "j_splash", "j_pareidolia", "j_mime", "j_hanging_chad", "j_sock_and_buskin",
           "j_hack", "j_dusk", "j_selzer", "j_credit_card", "j_chaos", "j_delayed_grat", "j_egg", "j_burglar", "j_dna",
           "j_sixth_sense", "j_faceless", "j_superposition", "j_todo_list", "j_seance", "j_riff_raff", "j_vagabond",
           "j_cloud_9", "j_rocket", "j_midas_mask", "j_luchador", "j_gift", "j_turtle_bean", "j_reserved_parking",
           "j_mail", "j_to_the_moon", "j_hallucination", "j_juggler", "j_drunkard", "j_golden", "j_diet_cola",
           "j_trading", "j_mr_bones", "j_troubadour", "j_certificate", "j_rough_gem", "j_ticket", "j_business",
           "j_matador", "j_invisible", "j_satellite", "j_cartomancer", "j_astronomer", "j_burnt", "j_8_ball",
           "j_marble", "j_merry_andy", "j_oops", "j_ring_master", "j_perkeo", "j_chicot", "j_space", "j_hiker",
           "j_baron", "j_shoot_the_moon", "j_raised_fist", "j_photograph", "j_scary_face", "j_smiley", "j_fibonacci",
           "j_even_steven", "j_odd_todd", "j_scholar", "j_walkie_talkie", "j_arrowhead", "j_onyx_agate", "j_triboulet",
           "j_ancient", "j_bloodstone"} | set(SUITJ)

def score(d, played, held, name=None, sc=None):
    """played/held: parsed cards (pc). returns (total, chips, mult, name, unmodeled)"""
    J = [j for j in (d.get("jokers") or {}).get("cards", []) if not (j.get("state") or {}).get("debuff")]
    keys = [j["key"] for j in J]; has = lambda k: k in keys
    eff = lambda j: (j.get("value") or {}).get("effect") or ""
    if name is None: name, sc = classify(played, has("j_four_fingers"), has("j_shortcut"))
    if has("j_splash"): sc = list(range(len(played)))
    L = (d.get("hands") or {}).get(name, {"chips": 0, "mult": 1, "played": 0, "played_this_round": 0})
    chips, mult = float(L["chips"]), float(L["mult"])
    rnd = d.get("round") or {}; hands_left = rnd.get("hands_left", 1); disc = rnd.get("discards_left", 0)
    boss = ((d.get("blinds") or {}).get("boss") or {})
    if boss.get("status") == "CURRENT" and boss.get("name") == "The Flint": chips, mult = chips / 2, mult / 2
    face = lambda c: has("j_pareidolia") or c["r"] in "JQK"
    unmodeled = [k for k in keys if k not in PASSIVE and k not in HANDMULT and k not in HANDCHIP and k not in HANDX
                 and k not in CUR_MULT and k not in CUR_CHIPS and k not in CUR_X and k not in
                 {"j_half", "j_stencil", "j_banner", "j_mystic_summit", "j_supernova", "j_ride_the_bus", "j_blackboard",
                  "j_runner", "j_green_joker", "j_card_sharp", "j_square", "j_trousers", "j_acrobat", "j_flower_pot",
                  "j_seeing_double", "j_blueprint", "j_brainstorm", "j_drivers_license", "j_misprint"}]
    scoring = [played[i] for i in sc if not played[i]["deb"]]
    photo_done = [False]; first = True
    for c in scoring:
        reps = 1 + (1 if c["seal"] == "RED" else 0)
        if first: reps += 2 * keys.count("j_hanging_chad")
        if face(c): reps += keys.count("j_sock_and_buskin")
        if c["r"] in "2345": reps += keys.count("j_hack")
        if hands_left == 1: reps += keys.count("j_dusk")
        reps += keys.count("j_selzer")
        for _ in range(reps):
            if c["enh"] == "STONE": chips += 50
            else: chips += chipv(c["r"]) + (30 if c["enh"] == "BONUS" else 0)
            if c["enh"] == "MULT": mult += 4
            if c["enh"] == "GLASS": mult *= 2
            if c["ed"] == "FOIL": chips += 50
            if c["ed"] == "HOLO": mult += 10
            if c["ed"] == "POLYCHROME": mult *= 1.5
            stone = c["enh"] == "STONE"
            for j in J:
                k = j["key"]; e = eff(j)
                if k == "j_blueprint":
                    i = J.index(j); k = J[i + 1]["key"] if i + 1 < len(J) else ""; e = eff(J[i + 1]) if i + 1 < len(J) else ""
                elif k == "j_brainstorm": k = J[0]["key"]; e = eff(J[0])
                if stone: continue
                if k in SUITJ and (c["s"] == SUITJ[k] or c["enh"] == "WILD"): mult += nums(e)[0]
                elif k == "j_fibonacci" and c["r"] in "A2358": mult += 8
                elif k == "j_scary_face" and face(c): chips += 30
                elif k == "j_smiley" and face(c): mult += 5
                elif k == "j_even_steven" and c["r"] in "2468T": mult += 4
                elif k == "j_odd_todd" and c["r"] in "A3579": chips += 31
                elif k == "j_scholar" and c["r"] == "A": chips += 20; mult += 4
                elif k == "j_walkie_talkie" and c["r"] in "T4": chips += 10; mult += 4
                elif k == "j_arrowhead" and c["s"] == "S": chips += 50
                elif k == "j_onyx_agate" and c["s"] == "C": mult += 7
                elif k == "j_triboulet" and c["r"] in "KQ": mult *= 2
                elif k == "j_photograph" and face(c) and (not photo_done[0] or c is photo_done[0]): mult *= 2; photo_done[0] = c
                elif k == "j_ancient":
                    m = re.search(r"(Heart|Diamond|Club|Spade|红桃|方片|方块|梅花|黑桃)", e)
                    if m and c["s"] == {"H":"H","D":"D","C":"C","S":"S","红":"H","方":"D","梅":"C","黑":"S"}[m.group(1)[0]]: mult *= 1.5
        first = False
    heldok = [c for c in held if not c["deb"]]
    for c in heldok:
        reps = 1 + (1 if c["seal"] == "RED" else 0) + keys.count("j_mime")
        for _ in range(reps):
            if c["enh"] == "STEEL": mult *= 1.5
            for k in keys:
                if k == "j_baron" and c["r"] == "K": mult *= 1.5
                if k == "j_shoot_the_moon" and c["r"] == "Q": mult += 13
    if has("j_raised_fist") and heldok:
        low = min(heldok, key=lambda c: RV[c["r"]])
        if low["enh"] != "STONE": mult += 2 * chipv(low["r"]) * keys.count("j_raised_fist")
    area = d.get("jokers") or {}
    for j in J:
        ed = (j.get("modifier") or {}).get("edition") if isinstance(j.get("modifier"), dict) else None
        if ed == "FOIL": chips += 50
        if ed == "HOLO": mult += 10
        k = j["key"]; e = eff(j)
        if k == "j_blueprint":
            i = J.index(j); k = J[i + 1]["key"] if i + 1 < len(J) else ""; e = eff(J[i + 1]) if i + 1 < len(J) else ""
        elif k == "j_brainstorm": k = J[0]["key"]; e = eff(J[0])
        cn = lambda what: name in CONTAINS[what]
        if k in HANDMULT and cn(HANDMULT[k]): mult += nums(e)[0]
        elif k in HANDCHIP and cn(HANDCHIP[k]): chips += nums(e)[0]
        elif k in HANDX and cn(HANDX[k]): mult *= nums(e)[0]
        elif k == "j_misprint": mult += 11.5  # random +0..23, use the mean
        elif k in CUR_MULT: mult += cur(e)
        elif k in CUR_CHIPS: chips += cur(e)
        elif k in CUR_X: mult *= cur(e, 1.0)
        elif k == "j_half" and len(played) <= 3: mult += 20
        elif k == "j_stencil": mult *= max(1, area.get("limit", 5) - area.get("count", len(J)) + keys.count("j_stencil"))
        elif k == "j_banner": chips += 30 * disc
        elif k == "j_mystic_summit" and disc == 0: mult += 15
        elif k == "j_supernova": mult += L.get("played", 0) + 1
        elif k == "j_ride_the_bus": mult += 0 if any(face(c) for c in scoring) else cur(e) + 1
        elif k == "j_blackboard" and all(c["s"] in "SC" or c["enh"] == "WILD" for c in held): mult *= 3
        elif k == "j_runner": chips += cur(e) + (15 if cn("straight") else 0)
        elif k == "j_green_joker": mult += cur(e) + 1
        elif k == "j_card_sharp" and L.get("played_this_round", 0) > 0: mult *= 3
        elif k == "j_square": chips += cur(e) + (4 if len(played) == 4 else 0)
        elif k == "j_trousers": mult += cur(e) + (2 if cn("two pair") else 0)
        elif k == "j_acrobat" and hands_left == 1: mult *= 3
        elif k == "j_flower_pot" and len({c["s"] for c in scoring if c["enh"] != "WILD"}) + sum(c["enh"] == "WILD" for c in scoring) >= 4: mult *= 3
        elif k == "j_seeing_double" and any(c["s"] == "C" for c in scoring) and any(c["s"] != "C" for c in scoring): mult *= 2
        elif k == "j_drivers_license" and cur(e) >= 16: mult *= 3
        if ed == "POLYCHROME": mult *= 1.5
    return chips * mult, chips, mult, name, unmodeled

def boss_rules(d):
    """Current boss constraints -> (legal(name, n_cards) -> bool, notes, tag(name) -> str)."""
    boss = ((d.get("blinds") or {}).get("boss") or {})
    if boss.get("status") != "CURRENT": return (lambda n, k: True), [], (lambda n: "")
    b = boss.get("name"); hv = d.get("hands") or {}; notes = []
    used = {k for k, v in hv.items() if v.get("played_this_round", 0) > 0}
    legal = lambda n, k: True; tag = lambda n: ""
    if b == "The Eye":
        legal = lambda n, k: n not in used
        notes.append(f"The Eye：本轮每种牌型只能打一次（已用 {sorted(used) or '无'}）→ 先规划 {(d.get('round') or {}).get('hands_left')} 手各用不同牌型，高分型留到最后")
    elif b == "The Mouth":
        if used: legal = lambda n, k: n in used; notes.append(f"The Mouth：已锁定 {sorted(used)}，其他牌型 0 分")
        else: notes.append("The Mouth：第一手锁定牌型！选后续手牌也能稳定凑出的型（有石头/Raised Fist → 高牌最稳），不是这一手最高分")
    elif b == "The Psychic":
        legal = lambda n, k: k == 5; notes.append("The Psychic：必须出 5 张（不足 5 张 0 分）")
    elif b == "The Ox":
        mx = max((v.get("played", 0) for v in hv.values()), default=0)
        top = {k for k, v in hv.items() if v.get("played", 0) == mx and mx > 0}
        tag = lambda n: "  ⚠ Ox 清零钱" if n in top else ""
        notes.append(f"The Ox：打 {sorted(top)} 会把钱清零")
    elif b == "The Arm": notes.append("The Arm：打出的牌型降 1 级 → 别用主力牌型试探")
    elif b == "The Tooth": notes.append("The Tooth：每打出 1 张 -$1 → 少出牌")
    elif b == "The Hook": notes.append("The Hook：每手随机弃 2 张手牌 → 别留关键牌等下一手")
    elif b == "The Needle": notes.append("The Needle：只有 1 手 → 这一手必须过线，买齐所有 +1")
    elif b == "The Water": notes.append("The Water：0 弃牌")
    elif b == "Cerulean Bell": notes.append("Cerulean Bell：有一张牌被强制选中，出牌必须包含它")
    elif b == "Verdant Leaf": notes.append("Verdant Leaf：卖掉 1 张小丑前所有牌失效")
    elif b == "The Serpent": notes.append("The Serpent：出/弃后只补 3 张")
    elif b in ("The House", "The Wheel", "The Mark", "The Fish"): notes.append(f"{b}：有牌面朝下（key 不可信）")
    return legal, notes, tag

def best_plays(d, top=6):
    hand = (d.get("hand") or {}).get("cards", [])
    P = [pc(c) for c in hand]; rows = []; un = []
    legal, _, _ = boss_rules(d)
    for k in range(1, min(5, len(P)) + 1):
        for combo in itertools.combinations(range(len(P)), k):
            played = [P[i] for i in combo]; held = [P[i] for i in range(len(P)) if i not in combo]
            t, ch, mu, name, un = score(d, played, held)
            if not legal(name, k): t = 0
            rows.append((t, name, combo, ch, mu))
    rows.sort(key=lambda r: (-r[0], len(r[2]))); out = []; seen = {}
    for r in rows:
        if seen.get(r[1], 0) >= 2: continue
        seen[r[1]] = seen.get(r[1], 0) + 1; out.append(r)
        if len(out) >= top: break
    return out, un, hand
