import json, copy
d = json.load(open("fixtures/run7-ante6-shop.json", encoding="utf-8"))
J = lambda key, label, eff, **m: {"key": key, "label": label, "set": "JOKER", "modifier": m, "value": {"effect": eff}, "cost": {"buy": 1, "sell": 1}, "state": []}
d["jokers"]["cards"] = [
    J("j_lusty_joker", "Lusty Joker", "打出的 红桃花色牌 在计分时给予+3倍率"),
    J("j_half", "Half Joker", "如果打出的牌 少于等于3张 +20倍率", rental=True),
    J("j_abstract", "Abstract Joker", "每有一张小丑牌 +3倍率 （当前为+12倍率）", edition="FOIL", perishable=4),
    J("j_ramen", "Ramen", "X1.95倍率 每弃掉一张牌 失去X0.01倍率"),
]
d["jokers"]["count"] = 4
d["cards"]["cards"] = [{"key": f"{s}_{r}", "set": "DEFAULT", "modifier": {}, "state": []} for s in "HDCS" for r in "23456789TJQKA"]
for h in d["hands"].values(): h.update(level=1)
d["hands"]["Pair"].update(chips=10, mult=2); d["hands"]["High Card"].update(chips=5, mult=1); d["hands"]["Three of a Kind"].update(chips=30, mult=3)
d["money"] = 4; d["ante_num"] = 5
d["blinds"] = {"small": {"name": "Small Blind", "status": "UPCOMING", "score": 25000}, "big": {"name": "Big Blind", "status": "UPCOMING", "score": 37500}, "boss": {"name": "The Manacle", "status": "UPCOMING", "score": 50000}}
ph = J("j_photograph", "Photograph", "打出的第一张人头牌 在计分时 会给予X2倍率", rental=True, perishable=5); ph["cost"] = {"buy": 1, "sell": 1}
ic = J("j_ice_cream", "Ice Cream", "+100筹码 每次出牌后 -5筹码"); ic["cost"] = {"buy": 5, "sell": 2}
merc = {"key": "c_mercury", "label": "Mercury", "set": "PLANET", "modifier": {}, "value": {"effect": ""}, "cost": {"buy": 3, "sell": 1}}
d["shop"]["cards"] = [ph, ic, merc]
json.dump(d, open("fixtures/run10-ante5-synthetic.json", "w", encoding="utf-8"), ensure_ascii=False)
