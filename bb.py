import sys, json, os, urllib.request, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
def rpc(method, params=None):
    body = {"jsonrpc": "2.0", "method": method, "id": 1}
    if params: body["params"] = params
    req = urllib.request.Request(os.environ.get("BALATROBOT_URL", "http://127.0.0.1:12346"), json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        return json.loads(urllib.request.urlopen(req, timeout=40).read())
    except urllib.error.URLError as e:
        sys.exit(f"Cannot reach BalatroBot at {req.full_url} ({e.reason}). Is the game running with the mod?")
def card(c):
    v = c.get("value", {}); m = c.get("modifier") or {}
    mods = ",".join(f"{k}={v2}" for k, v2 in m.items()) if isinstance(m, dict) else ""
    cost = c.get("cost", {})
    if c.get("set") in ("DEFAULT", "ENHANCED"):
        base = c.get("key", "?")
        extra = "" if c.get("set") == "DEFAULT" else f" [{c.get('label')}: {v.get('effect','')}]"
        st = c.get("state") or {}
        dbf = " DEBUFF" if st.get("debuff") else ""
        if c.get("label") == "Gold Card": extra = "(G)"
        return f"{base}{extra}{' {'+mods+'}' if mods else ''}{dbf}"
    eff = (v.get("effect") or "").replace("\n", " ")
    return f"{c.get('key')} «{c.get('label')}» ${cost.get('buy')}/sell{cost.get('sell')} {'{'+mods+'} ' if mods else ''}| {eff}"
def area(d, name, title=None):
    a = d.get(name)
    if not a: return
    cs = a.get("cards", [])
    print(f"-- {title or name} ({a.get('count')}/{a.get('limit')})")
    for i, c in enumerate(cs): print(f"   [{i}] {card(c)}")
def show(d, full=False):
    r = d.get("round", {})
    print(f"STATE={d.get('state')} ante={d.get('ante_num')} round={d.get('round_num')} ${d.get('money')} won={d.get('won')} | hands_left={r.get('hands_left')} discards_left={r.get('discards_left')} chips={r.get('chips')} reroll=${r.get('reroll_cost')}")
    for k, b in (d.get("blinds") or {}).items():
        print(f"   blind {k}: {b.get('name')} [{b.get('status')}] score={b.get('score')} tag={b.get('tag_name','')}:{(b.get('tag_effect') or '')[:60]} eff={(b.get('effect') or '')[:80]}")
    area(d, "jokers"); area(d, "consumables")
    h = d.get("hand")
    if h and h.get("cards"):
        cs = h["cards"]; order = "23456789TJQKA"
        print(f"-- hand ({len(cs)}): " + "  ".join(f"{i}:{card(c)}" for i, c in enumerate(cs)))
    for n in ("shop", "vouchers", "packs", "pack"): area(d, n)
    lv = {k: v for k, v in (d.get("hands") or {}).items() if v.get("level", 1) > 1 or full}
    if lv: print("-- hand levels: " + "; ".join(f"{k} L{v['level']} {v['chips']}x{v['mult']}" for k, v in lv.items()))
    if d.get("used_vouchers"): print("-- vouchers:", d["used_vouchers"])
    if full:
        left = {}
        for c in d.get("cards", {}).get("cards", []): left.setdefault(c["key"][0], []).append(c["key"][2:])
        print("-- deck left:", {k: "".join(sorted(v, key="23456789TJQKA".index)) for k, v in left.items()})
# ---------- advisor ----------
import itertools
RV = {r: i for i, r in enumerate("23456789TJQKA", 2)}
def chipv(r): return 11 if r == "A" else 10 if r in "TJQK" else int(r)
def pc(c):
    m = c.get("modifier") or {}
    if not isinstance(m, dict): m = {}
    k = c.get("key", "X_X"); enh = m.get("enhancement")
    return {"s": k[0], "r": k[2:], "enh": enh, "ed": m.get("edition"), "seal": m.get("seal"), "deb": bool((c.get("state") or {}).get("debuff"))}
def classify(cs):
    """returns (hand name, scoring idx list) for list of parsed cards"""
    n = len(cs); idx = list(range(n))
    real = [i for i in idx if cs[i]["enh"] != "STONE"]
    stones = [i for i in idx if cs[i]["enh"] == "STONE"]
    by = {}
    for i in real: by.setdefault(cs[i]["r"], []).append(i)
    groups = sorted(by.values(), key=lambda g: (-len(g), -RV[cs[g[0]]["r"]]))
    flush = False
    if len(real) == 5:
        for s in "HDCS":
            if all(cs[i]["s"] == s or cs[i]["enh"] == "WILD" for i in real): flush = True
    straight = False
    if len(real) == 5 and len(by) == 5:
        v = sorted(RV[cs[i]["r"]] for i in real)
        straight = v[4] - v[0] == 4 or v == [2, 3, 4, 5, 14]
    g = [len(x) for x in groups] + [0, 0]
    if g[0] == 5: name, sc = ("Flush Five" if flush else "Five of a Kind"), real
    elif flush and g[0] == 3 and g[1] == 2: name, sc = "Flush House", real
    elif flush and straight: name, sc = "Straight Flush", real
    elif g[0] == 4: name, sc = "Four of a Kind", groups[0]
    elif g[0] == 3 and g[1] == 2: name, sc = "Full House", real
    elif flush: name, sc = "Flush", real
    elif straight: name, sc = "Straight", real
    elif g[0] == 3: name, sc = "Three of a Kind", groups[0]
    elif g[0] == 2 and g[1] == 2: name, sc = "Two Pair", groups[0] + groups[1]
    elif g[0] == 2: name, sc = "Pair", groups[0]
    else: name, sc = "High Card", (groups[0][:1] if groups else [])
    return name, sorted(set(sc) | set(stones))
def advise(d, top=8):
    hand = d.get("hand", {}).get("cards", [])
    if not hand: return
    P = [pc(c) for c in hand]; lv = d.get("hands", {}); out = []
    for k in range(1, 6):
        for combo in itertools.combinations(range(len(P)), k):
            cs = [P[i] for i in combo]; name, sc = classify(cs)
            L = lv.get(name, {"chips": 0, "mult": 1}); chips = L["chips"]; mult = L["mult"]; x = 1.0
            for j in sc:
                c = cs[j]
                if c["deb"]: continue
                if c["enh"] == "STONE": chips += 50
                else: chips += chipv(c["r"]) + (30 if c["enh"] == "BONUS" else 0)
                if c["enh"] == "MULT": mult += 4
                if c["enh"] == "GLASS": x *= 2
                if c["ed"] == "FOIL": chips += 50
                if c["ed"] == "HOLO": mult += 10
                if c["ed"] == "POLYCHROME": x *= 1.5
            out.append((chips * mult * x, name, combo, chips, mult, x, len(sc)))
    out.sort(key=lambda t: -t[0]); seen = {}; rows = []
    for t in out:
        key = (t[1], tuple(sorted(hand[i]["key"] for i in t[2])))
        kk = (t[1], t[6])
        if seen.get(kk, 0) >= 2: continue
        seen[kk] = seen.get(kk, 0) + 1; rows.append(t)
        if len(rows) >= top: break
    print("-- base plays (no jokers):")
    for sc_, name, combo, chips, mult, x, n in rows:
        print(f"   {name:16s} idx={list(combo)} [{' '.join(hand[i]['key'] for i in combo)}] {chips}x{mult}{'x'+str(x) if x!=1 else ''} = {int(sc_)}")
    suits = {s: sum(1 for p in P if p["s"] == s and p["enh"] != "STONE") for s in "HDCS"}
    left = {}; 
    for c in d.get("cards", {}).get("cards", []):
        p = pc(c); left.setdefault(p["s"], []).append(p["r"])
    print("-- suits in hand:", suits, "| deck left:", {k: "".join(sorted(v, key="23456789TJQKA".index)) for k, v in left.items()}, f"({sum(len(v) for v in left.values())})")
_show = show
def show(d, full=False):
    _show(d, False)
    if d.get("state") == "SELECTING_HAND":
        advise(d, top=4)
        import score as S
        rows, un, hand = S.best_plays(d)
        r = d.get("round", {}); need = 0
        for b in (d.get("blinds") or {}).values():
            if b.get("status") == "CURRENT": need = b.get("score", 0) - (r.get("chips") or 0)
        _, notes, btag = S.boss_rules(d)
        for n in notes: print("   ⚠ BOSS " + n)
        print(f"-- best plays (with jokers){' UNMODELED: ' + ','.join(un) if un else ''} | still need {need}")
        for t, name, combo, ch, mu in rows:
            print(f"   {name:16s} idx={list(combo)} [{' '.join(hand[i]['key'] for i in combo)}] {ch:g}x{mu:g} = {int(t)}{'  <-- WINS' if t >= need > 0 else ''}{'  (boss 禁止)' if t == 0 else ''}{btag(name)}")
    if d.get("state") in ("SHOP", "SMODS_BOOSTER_OPENED"):
        try:
            import shop, os
            json.dump(d, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "last-shop.json"), "w", encoding="utf-8"), ensure_ascii=False)
            shop.advise(d, n=100)
        except Exception as e:
            print("-- shop advisor error:", e)
    if full:
        lv = d.get("hands") or {}
        print("-- all hand levels: " + "; ".join(f"{k} L{v['level']} {v['chips']}x{v['mult']} played{v.get('played')}" for k, v in lv.items()))
        left = {}
        for c in d.get("cards", {}).get("cards", []): left.setdefault(c["key"][0], []).append(c["key"][2:])
        print("-- deck left:", {k: "".join(sorted(v, key="23456789TJQKA".index)) for k, v in left.items()})

def sim(d, spec):
    """spec: 'H_K S_K D_5 | C_2 C_3'  (played | held) -> score with current jokers/levels"""
    import score as S
    def mk(tok):
        key, *mods = tok.split(":"); c = {"s": key[0], "r": key[2:], "enh": None, "ed": None, "seal": None, "deb": False, "key": key}
        for m in mods:
            if m in ("RED", "GOLD", "BLUE", "PURPLE"): c["seal"] = m
            elif m in ("FOIL", "HOLO", "POLYCHROME"): c["ed"] = m
            else: c["enh"] = m
        return c
    a, _, b = spec.partition("|")
    t, ch, mu, name, un = S.score(d, [mk(x) for x in a.split()], [mk(x) for x in b.split()])
    print(f"SIM {name}: {ch:g} x {mu:g} = {int(t)}{' UNMODELED: ' + ','.join(un) if un else ''}")

if __name__ == "__main__":
    args = sys.argv[1:]; full = "-f" in args; args = [a for a in args if a != "-f"]
    m = args[0]
    if m == "sim": sim(rpc("gamestate")["result"], args[1]); sys.exit(0)
    if m == "rollfor":
        # reroll until the advisor says 买 / a Negative/Polychrome/Rare joker shows / money would drop below floor
        floor = int(args[1]) if len(args) > 1 else 0; maxn = int(args[2]) if len(args) > 2 else 6
        import shop
        for i in range(maxn + 1):
            d = rpc("gamestate")["result"]; lines = []
            shop.advise(d, n=60, out=lines.append)
            hit = [l for l in lines if "→ 买" in l and "→ 买不起" not in l]
            special = [c.get("label") for c in (d.get("shop") or {}).get("cards", []) if c.get("set") == "JOKER"
                       and ((c.get("modifier") or {}) if isinstance(c.get("modifier"), dict) else {}).get("edition") in ("NEGATIVE", "POLYCHROME")]
            cost = (d.get("round") or {}).get("reroll_cost", 5); money = d.get("money") or 0
            if (i > 0 and (hit or special)) or i == maxn or money - cost < floor:
                show(d); print(f"== rollfor: {i} 次刷新后停（{'顾问说买' if hit else '特殊版本 ' + str(special) if special else '到底线/次数'}）"); break
            r = rpc("reroll")
            if "error" in r: print("ERROR:", r["error"]); break
        sys.exit(0)
    if m == "shop":
        import shop; shop.advise(rpc("gamestate")["result"], n=int(args[1]) if len(args) > 1 else 200); sys.exit(0)
    p = json.loads(args[1]) if len(args) > 1 else None
    res = rpc(m, p)
    if "error" in res: print("ERROR:", json.dumps(res["error"], ensure_ascii=False)); sys.exit(1)
    r = res["result"]
    if isinstance(r, dict) and "state" in r: show(r, full)
    else: print(json.dumps(r, ensure_ascii=False)[:3000])

