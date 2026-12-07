# Balatro 金注清单（开局前从头读一遍）

来源：nekoni / gendovr / balatrowiki 金注攻略，JackPotts 规则 bot（白注 3.7-14%），Astra GPT bot（Black/Gold 两胜），BalatroBench，我自己 19 局（1 胜）。原始逐局记录在 `RUNLOG.zh.md`。

## 0. 工具（每一步都用，不心算）
| 场合 | 命令 | 看什么 |
|---|---|---|
| 任何时候 | `bb.py gamestate` | 出牌时 `best plays (with jokers)` 是精确分；`⚠ BOSS` 行是 Boss 限制（禁止的出法已置 0） |
| 商店/开包 | 自动输出「商店顾问」 | 每手均分、下一关几手、底注 8 Boss 几手、每张小丑贡献、候选 → 买/考虑/跳过/别买、冲突/核心替换警告 |
| 想刷新 | `bb.py rollfor <底线$> [最多次数]` | 自动刷到顾问说「买」/出现负片或多彩小丑/钱到底线为止 |
| 假设出法 | `bb.py sim "H_K S_K \| C_2"` | 出牌 \| 留手 |
| 精算 | `bb.py shop 200` | 200 手蒙特卡洛 |
- `buy`/`sell`/`use`/`skip`/`play`/`discard` 每条单独执行，不串联；连续弃牌/出牌前重读手牌（索引会变）。
- 不拿变异操作当"检查"。
- 顾问的盲区：不会弃牌（均分偏低，用作相对比较），经济/生成类小丑分数为 0（看分级），成长型现值偏低。

## 1. 开局
- 牌组：Blue（+1 手）> Red（+1 弃）> Abandoned（无人头牌，Baron/Photograph 废）。
- 档案 3 号；Steam 已开着就不重开。

## 2. 每个底注进来先做（BLIND_SELECT）
1. 看三个标签和 Boss。Boss 决定本底注商店买什么（见 §6）。有 Director's Cut 用 `reroll_boss` 换掉 Ox/Eye/Mouth/Needle/Violet Vessel/Wall 中我克制不了的。
2. **小盲注（金注 $0 奖励）**：标签好就跳 —— Investment($25)、Economy、Coupon、Negative/Polychrome/Holo/Foil、Rare/Uncommon、Charm/Meteor(主牌型)/Ethereal、Voucher、Skip(后期)、Handy/Garbage。Boss Tag 看情况。
   - 不跳的情况：Marble+Hologram 等「每次选盲注成长」的引擎；手里没有计分小丑（底注 1-2 还没加倍率）；跳了会过不了 Boss。
3. **大盲注**：默认打（钱 + 商店）。只在「钱 ≥$10 且标签是钱/Throwback 成长」时跳。**底注 8 大盲注绝不为钱跳**（后面没有商店）。
4. 跳完立刻 `gamestate` 确认标签落地（skip 已打补丁会等）。

## 3. 商店
**钱的底线**（利息 $1/每 $5，封顶 $5）：
| 底注 | 正常 | 顾问「底注 8 Boss >5 手」（⚠ 钱该花了） |
|---|---|---|
| 1-2 | 不留，先买第一张计分小丑 | – |
| 3-4 | $25（只为过关必需的计分小丑破线） | $15 |
| 5 | $25 | $25 → 其余刷新 |
| 6 | – | $10 |
| 7 | – | $5 |
| 8 | – | $0，全部花掉 |
- 刷新后剩的钱必须还够买一张普通小丑（$5）。
- 同时最多 1 张租赁；钱 <$5 不拿租赁。永恒只拿整局核心（X 倍率/引擎），永恒弱小丑 = 永久废格。永恒租赁基本不拿。
- 易腐 X 倍率：过期前一个底注必须已有替代。
- 卖了再买亏一半，别来回倒。

**买什么（按优先级）**
1. 底注 1-2：任意无租赁的 +倍率（Jolly/Zany/Joker/Greedy 系/Half/Abstract/Misprint/Ride the Bus/Green/Supernova），+ 一张经济。
2. 底注 3-5：**X 倍率**。条件宽的：Card Sharp(单牌型)、Hologram(配 Marble/标准包/DNA)、Cavendish、Constellation(配星球)、Steel Joker、Throwback(跳标签)、Madness(配永恒)、Ramen、Acrobat、Duo/Trio/Family/Order/Tribe(主牌型)、Blueprint、Baron(+Mime+钢 K)、Campfire、Obelisk。
3. 底注 5 起顾问「底注 8 Boss 要 >10 手」= 缺 X 倍率，钱全部用在刷新找 S 级。
4. 底注 7 起为终局 Boss 留位：Luchador / Chicot / Director's Cut。
5. 星球全砸主牌型；Celestial 包、Telescope；Black Hole 最先拿。
6. 优惠券：Grabber/Nacho Tong > Paint Brush > Wasteful > Clearance Sale(底注 6 前) > Telescope > Overstock > Reroll Surplus > Director's Cut(后期) > Seed Money。不拿 Petroglyph/Magic Trick/Blank。
7. 塔罗：Hermit（钱翻倍到 $20）、Temperance（高售价时）、Fool（复制行星）、Justice(Glass)、Death/Strength。不买 Wheel of Fortune。
8. 幻灵：Ectoplasm/Ankh/Hex/Wraith 视情况；不拿 Sigil/Ouija。
- **冲突对**（顾问会标）：Banner×Mystic/Hit the Road/Castle/Yorick（弃牌成长的），Stencil×Abstract/Riff-Raff，Vampire×Glass/Lucky Cat，Oops×Glass/Cavendish/Gros Michel，Obelisk×Supernova，Ceremonial×Madness。
- **陷阱**：Photograph 在 +倍率体系里只乘基础倍率；Gros Michel 1/6 消失。

**排序**：+筹码 → +倍率 → X 倍率（左到右）。Blueprint 放在要复制的牌左边。Ceremonial Dagger 吃完 Egg 立刻挪到最右。

## 4. 出牌
- 定一个主牌型（行星 + 小丑都押它），备一个第二牌型应付 Boss。Card Sharp：每回合第一手就打主牌型启动。
- 「隐形弃牌」：主牌型 + 2-3 张垫牌一起出，循环牌组。
- Acrobat/Dusk：先算最后一手 ×3 的分，再倒推前几手要垫多少。
- 赢的那手能用更少的牌就用更少（Tooth/Hiker 之外也省牌）。
- 打不赢的回合：Mr. Bones 需 ≥25%；Luchador 在 Boss 里先打一手，确认打不过再卖。

## 5. Gold 注分数表（小 / 大 / Boss）
| 底注 | 小 | 大 | Boss(2x) | The Wall(4x) |
|---|---|---|---|---|
| 1 | 300 | 450 | 600 | – |
| 2 | 1,000 | 1,500 | 2,000 | 4,000 |
| 3 | 3,200 | 4,800 | 6,400 | 12,800 |
| 4 | 9,000 | 13,500 | 18,000 | 36,000 |
| 5 | 25,000 | 37,500 | 50,000 | 100,000 |
| 6 | 60,000 | 90,000 | 120,000 | 240,000 |
| 7 | 110,000 | 165,000 | 220,000 | 440,000 |
| 8 | 200,000 | 300,000 | 400,000 | Violet Vessel 1,200,000 |

## 6. Boss（顾问会在出牌时提示，下表是商店阶段的准备）
| Boss | 准备 / 打法 |
|---|---|
| The Needle（1 手） | 进这个底注就看顾问的「单手 ≥ 目标概率」，<30% 时两个商店全买单手爆发（X 倍率、Mult/Glass 牌、主牌型行星），别靠 Misprint；弃牌全用来找牌（第 19 局死因） |
| The Eye（牌型不重复） | 排好 N 手 N 种牌型，弱的先出，最强留最后 |
| The Mouth（一种牌型） | 第一手前选「整回合能稳定凑出」的型；有石头/Raised Fist → 高牌；Card Sharp 白给 |
| The Psychic（必须 5 张） | Pair 流带 3 张垫牌 |
| The Ox（最常用牌型钱清零） | 开打前把钱花掉，或改打第二牌型/单张 |
| The Tooth（每张 -$1） | 进前存钱，少出牌 |
| The Arm（牌型降级） | 第二牌型垫分，主牌型留斩杀手 |
| The Flint（基础减半） | 靠小丑 |
| The Wall（4x） | 进前火力要够 ×1.8 余量 |
| The Hook（每手弃 2 张） | 先打大牌型 |
| The Serpent（只补 3 张） | 每次 ≤3 张 |
| The Water（0 弃）/ Manacle（手牌 -1） | 照常 |
| The Plant / Club / Goad / Window / Head / Pillar | 看 DEBUFF 标记，别押单花色/人头 |
| House / Wheel / Fish / Mark | 牌面朝下，先打明牌 |
| Verdant Leaf | 留一张便宜可卖小丑，开局就卖 |
| Crimson Heart | 不靠单一核心；按最差情况算 |
| Cerulean Bell | 出牌必须含被强制选中的牌 |
| Amber Acorn | 开打后 rearrange 排回 |
| Violet Vessel（6x） | 底注 7 起囤 X 倍率 + Luchador/Chicot/Director's Cut |

## 7. 打通过/接近的引擎
- Card Sharp X3 + Hologram + 单对子（第 7 局通关）。
- Blueprint + Card Sharp = X9（易腐会过期，算好时间）。
- Marble + Hologram（+标准包）：底注 7 到 X6；配 Raised Fist（出石头/低牌，留高牌）。
- Throwback + 每底注跳小盲注 → X3.25。
- Ceremonial Dagger + Egg → 永久 +40 倍率（不要为它卖 X 倍率）。

## 8. API 行为（已打补丁的不用再防）
- 已修：`cash_out` 等本轮结算写完再领（以前会领到上一轮的钱）；`cash_out`/`reroll`/`skip` 等标签效果落地再返回；开包时可 `sell`/`use`；标签开的包可正常选/跳。
- `won` 不可靠，以 profile.jkr 为准；通关后先 `endless`。
- Luchador 生效后 gamestate 的 Boss 分数不变，实际 1/3。
- 卡死：重开游戏（CloseMainWindow，不 kill）→ `load` 存档备份。
