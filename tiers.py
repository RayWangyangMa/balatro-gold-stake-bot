"""Gold-stake joker tiers for the shop advisor.
tier: S = carry to ante 8 (X-mult or strong scaling)   A = strong, keeps value late
      B = good bridge / early power                     C = weak or niche
      X = trap for my builds (don't buy)
flags: grow = scaling (current value understates it), econ = makes money, x = multiplies mult
"""
T = {}
def _t(tier, flags, note, *keys):
    for k in keys: T[k] = (tier, set(flags.split()) if flags else set(), note)

# ---- S: X-mult engines / carries
_t("S", "x", "复制右边小丑，放在最强 X 倍率左边", "j_blueprint")
_t("S", "x", "复制最左边小丑", "j_brainstorm")
_t("S", "x", "X3，香蕉会在 1/1000 消失", "j_cavendish")
_t("S", "x", "同回合重复牌型 X3，配单一牌型（对子）", "j_card_sharp")
_t("S", "x grow", "每加一张牌 +X0.25，配标准包/DNA/Marble", "j_hologram")
_t("S", "x grow", "每用一张星球 +X0.1，配天体包", "j_constellation")
_t("S", "x", "手里每张 K X1.5", "j_baron")
_t("S", "x", "打出 K/Q 各 X2", "j_triboulet")
_t("S", "x grow", "每卖一张牌 +X0.25，Boss 后重置", "j_campfire")
_t("S", "x grow", "选盲注时摧毁一张小丑 +X0.5（会吃非永恒小丑）", "j_madness")
_t("S", "x grow", "吃掉增强牌 +X0.1", "j_vampire")
_t("S", "x grow", "幸运牌触发 +X0.25", "j_lucky_cat")
_t("S", "x", "牌组里每张钢铁牌 +X0.2", "j_steel_joker")
_t("S", "x grow", "每碎一张玻璃 +X0.75", "j_glass")
_t("S", "x grow", "不打最常用牌型时 +X0.2", "j_obelisk")
_t("S", "x", "指定花色每张 X1.5", "j_ancient")
_t("S", "x grow", "每跳一次盲注 +X0.25", "j_throwback")
_t("S", "x", "含对子 X2", "j_duo")
_t("S", "x", "含三条 X3", "j_trio")
_t("S", "x", "含四条 X4", "j_family")
_t("S", "x", "含顺子 X3", "j_order")
_t("S", "x", "含同花 X2", "j_tribe")
_t("S", "x", "最后一手 X3", "j_acrobat")
_t("S", "x", "≥16 张增强牌 X3", "j_drivers_license")
_t("S", "x", "花色凑齐 4 种 X3", "j_flower_pot")
_t("S", "x", "梅花 + 其他花色 X2", "j_seeing_double")
_t("S", "x", "手里全是黑桃/梅花 X3", "j_blackboard")
_t("S", "x", "空小丑位越多越强", "j_stencil")
_t("S", "x grow", "传奇", "j_caino", "j_yorick", "j_perkeo", "j_chicot")
_t("S", "x grow", "弃 J 叠 X0.5", "j_hit_the_road")
_t("S", "x", "1/2 几率 X1.5（红心）", "j_bloodstone")
_t("S", "x", "每张罕见小丑 X1.5", "j_baseball")
_t("S", "x", "指定点数+花色的牌 X2（每回合换）", "j_idol")
_t("A", "x", "每 6 手一次 X4", "j_loyalty_card")
_t("B", "x", "X2，每弃一张 -X0.01（少弃牌）", "j_ramen")
_t("A", "", "红桃=方片、黑桃=梅花，同花更容易", "j_smeared")

# ---- A: strong additive / scaling / retrigger
_t("A", "grow", "单一牌型越打越强", "j_supernova")
_t("A", "grow", "无人头连打 +1 倍率", "j_ride_the_bus")
_t("A", "grow", "每出一手 +1，每弃 -1", "j_green_joker")
_t("A", "grow", "两对每次 +2 倍率（永久）", "j_trousers")
_t("A", "grow", "4 张牌出牌 +4 筹码（永久）", "j_square")
_t("A", "grow", "每打 2 +8 筹码", "j_wee")
_t("A", "grow", "顺子 +15 筹码（永久）", "j_runner")
_t("A", "", "其他小丑售价加倍率，后期 +15~30", "j_swashbuckler")
_t("A", "", "出 ≤3 张 +20 倍率，配对子", "j_half")
_t("A", "", "对子 +50 筹码", "j_sly")
_t("A", "", "对子 +8 倍率", "j_jolly")
_t("A", "", "每张小丑 +3 倍率", "j_abstract")
_t("A", "", "人头 +30 筹码 / 人头 +5 倍率", "j_scary_face", "j_smiley")
_t("A", "", "重触发", "j_sock_and_buskin", "j_hanging_chad", "j_dusk", "j_hack", "j_selzer", "j_mime")
_t("A", "", "所有打出的牌都计分", "j_splash")
_t("A", "", "所有牌都是人头牌", "j_pareidolia")
_t("A", "", "4 张同花/顺子", "j_four_fingers", "j_shortcut")
_t("A", "", "手里最小牌 2x 点数加倍率", "j_raised_fist")
_t("A", "", "手里每张 Q +13 倍率", "j_shoot_the_moon")
_t("A", "", "保留 1 张星球（天体包）", "j_astronomer")
_t("A", "econ", "首手单张时复制一张进牌组（配 Hologram）", "j_dna")
_t("A", "", "额外 +1 手牌", "j_juggler", "j_troubadour", "j_merry_andy", "j_turtle_bean")
_t("A", "", "+1 出牌", "j_burglar")

# ---- B: bridges / decent economy
_t("B", "", "+倍率 过渡", "j_joker", "j_zany", "j_mad", "j_crazy", "j_droll", "j_greedy_joker",
   "j_lusty_joker", "j_wrathful_joker", "j_gluttenous_joker", "j_fibonacci", "j_even_steven", "j_scholar",
   "j_walkie_talkie", "j_onyx_agate", "j_red_card", "j_flash", "j_fortune_teller", "j_erosion", "j_bootstraps",
   "j_ceremonial", "j_mystic_summit", "j_banner")
_t("B", "", "+筹码 过渡", "j_wily", "j_clever", "j_devious", "j_crafty", "j_odd_todd", "j_arrowhead",
   "j_blue_joker", "j_stone", "j_bull", "j_castle", "j_stuntman")
_t("B", "", "临时：+筹码/倍率 逐手衰减", "j_ice_cream", "j_popcorn")
_t("B", "", "随机 +0~23 倍率", "j_misprint")
_t("B", "econ", "赚钱", "j_golden", "j_cloud_9", "j_rocket", "j_to_the_moon", "j_egg", "j_gift", "j_satellite",
   "j_delayed_grat", "j_business", "j_reserved_parking", "j_mail", "j_trading", "j_rough_gem", "j_ticket",
   "j_faceless", "j_todo_list", "j_matador", "j_midas_mask")
_t("B", "econ", "可负债 $20，早期买第一张计分小丑", "j_credit_card")
_t("B", "", "生成塔罗/星球/幻灵", "j_8_ball", "j_superposition", "j_vagabond", "j_cartomancer", "j_hallucination",
   "j_sixth_sense", "j_seance")
_t("B", "", "开局生成 2 张普通小丑（配 Abstract；和 Stencil 冲突）", "j_riff_raff")
_t("B", "", "开局加 1 张带蜡封的牌", "j_certificate")
_t("B", "", "开局加 1 张石头牌（配 Hologram/Stone/Raised Fist）", "j_marble")
_t("B", "", "商店可出重复小丑", "j_ring_master")
_t("B", "", "概率翻倍（配 Lucky/Bloodstone/8 Ball；和 Glass 冲突）", "j_oops")
_t("B", "", "1/4 概率升级打出的牌型", "j_space")
_t("B", "", "首次弃牌升级弃掉的牌型", "j_burnt")
_t("B", "", "打出的牌永久 +5 筹码", "j_hiker")
_t("B", "econ", "卖掉送 Double Tag", "j_diet_cola")
_t("B", "", "过 2 回合后卖掉复制一张小丑", "j_invisible")
_t("B", "", "卖掉禁用当前 Boss（终局 Boss 救命）", "j_luchador")
_t("B", "", "每店免费刷新 1 次", "j_chaos")
_t("B", "", "+1 弃牌", "j_drunkard")
_t("B", "", "分数 ≥25% 时免死一次后消失", "j_mr_bones")

# ---- X: traps for +mult builds
_t("X", "", "X2 在逐张计分时触发，只乘基础倍率；+倍率体系里几乎没用", "j_photograph")
_t("X", "", "1/6 回合消失，租赁时更亏", "j_gros_michel")

def get(key):
    return T.get(key, ("?", set(), "未分级"))
