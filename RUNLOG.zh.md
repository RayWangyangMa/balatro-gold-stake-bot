# 历次对局记录（第 1-18 局原始教训；精简版规则见 PLAYBOOK.zh.md）

来源：nekoni 11 连胜攻略、Steam「how do people beat gold consistently」、gendovr、オガ memo、balatrohq、Mancunion、balatrowiki。

## 0. 每一步的硬规则
- 每次出牌前跑 `bb.py gamestate`，看 `-- best plays (with jokers)` 的精确分，不估算。
- 每进一个底注先看 Boss 是谁（BLIND_SELECT 里就能看到），当场决定这个底注的商店要买什么来对付它。
- 离开商店前：算出下一关「最大一手」和「期望总分」，够不到就继续花钱，够得到就存钱。
- `buy` / `sell` / `use` 单独一条命令，不串联，不当"检查"用。
- **商店顾问**：进商店或开包时 `bb.py` 自动输出「== 商店顾问 ==」（`shop.py`，蒙特卡洛 100 手；`bb.py shop` 跑 200 手）。买小丑或星球前必须看它：
  - 「→ 别买 / 跳过」的不买，除非级 S/成长型而且我说得出它在之后几个底注怎么涨。
  - 「已有小丑贡献」里贡献最低、非永恒的那张就是满位时要卖的。
  - 「底注 8 Boss → 现在需要 N 手」到底注 5 还 >10 手，说明缺 X 倍率，商店优先刷 S 级。
  - 「效果未建模」的（经济、生成牌、Baseball/Idol 等）分数是 0，只看分级和备注。
  - 分级表在 `tiers.py`，打完一局按实际体验改。

## 1. 经济（最重要）
- 目标：底注 2 结束前到 $25，之后一直不低于 $25（利息 $5/轮）。
- 低于 $25 时只买：过关必需的计分小丑、经济小丑、$3 以内直接加分的消耗牌。
- 重掷：只在 $25 以上的余钱里掷；一个商店最多 3 次。
- 经济小丑优先：Golden Joker、Rocket、Cloud 9、To the Moon、Egg、Business Card、Delayed Gratification、Mail-In Rebate、Rough Gem(未解锁)、Matador。底注 7-8 卖掉换倍率。
- 塔罗：Hermit 永远拿；Temperance 有高售价小丑时拿。
- 不买 Wheel of Fortune。

## 2. 贴纸
- Rental：底注 5 以前绝不买；之后最多 1 张，且收入能覆盖。
- Perishable：只当 5 轮桥梁；不买会成长的 perishable（成长作废）。
- Eternal：只买整局都要留的（成长/X 倍率/经济除外——经济的 eternal 不买）。

## 3. 跳盲注
- 默认不跳。例外：底注 1 的 Investment、Economy(钱多时)、Coupon、Speed、底注 2+ 的 Orbital(主牌型)/Negative(当前商店有好小丑时无意义，它作用于下一张)。
- 免费小丑类标签(Uncommon/Rare/Top-up)不为它跳。

## 4. 牌型路线
- 定一个主牌型，行星全砸它。牌型分数 ≈ 等级的平方，行星比小丑稳。
- 等级目标：底注 2 → L2-3；底注 3-4 → L3-5；底注 5-6 → L6-9；底注 7 → L12 左右。
- 首选：Straight / Flush / Full House（5 张全计分，吃行星最多）。有 Supernova/成长型小丑且拿不到行星时才走 Pair / Two Pair。
- 只押同花不稳（花色 Boss）；备一个第二牌型。
- 减牌：Hanged Man 先删 2/5/6/7/8 等不在主牌型里的牌；Death/Strength 堆同点数。
- Telescope 一旦确定主牌型就买；Celestial 包优先。

## 5. 小丑节奏
- 底注 1：一张无 rental 的 +Mult 或 +Chips（Joker、Misprint、Gros Michel、Popcorn、Half Joker、Mystic Summit、Abstract、Green Joker、Ride the Bus、Supernova、Banner、Scary Face…）。
- 底注 2：再一张加倍率 + 一张经济。
- 底注 4-5：必须有 X 倍率上线。底注 6：2-3 个 X 倍率。
  - 条件宽的 X 倍率：Cavendish、Hologram、Constellation、Madness(配 eternal)、Photograph(+Hanging Chad)、Steel Joker、Glass 牌、Ramen、Card Sharp、Acrobat、Throwback、Campfire、Obelisk(非主牌型时)、Bloodstone/Ancient、Baron、Blackboard、The Family/Order/Trio…、Blueprint。
- 成长型越早拿越好：Green Joker、Ride the Bus、Supernova、Red Card、Flash Card、Constellation、Hologram、Square、Runner、Wee(未解锁)、Castle、Hiker。
- 顺序：+Chips → +Mult → X Mult（左到右）。Blueprint 放在要复制的牌左边。
- 高价值功能牌：Hanging Chad、Mime、Turtle Bean、Juggler、Troubadour、Drunkard、Chaos the Clown、Seltzer(打 Violet Vessel)、Mr. Bones、Luchador(卖掉废 Boss)。

## 6. 优惠券优先级
Grabber/Nacho Tong(成长型按手数) > Paint Brush > Wasteful > Clearance Sale(底注 6 前) > Telescope(主牌型定了) > Overstock > Reroll Surplus > Director's Cut(后期) > Seed Money(钱稳后)。
Hieroglyph 只在分数落后时拿。不拿 Petroglyph、Magic Trick、Blank。

## 7. Gold 注分数表（小 / 大 / Boss）
| 底注 | 小 | 大 | Boss(2x) | The Wall(4x) | The Needle(1x,一手) |
|---|---|---|---|---|---|
| 1 | 300 | 450 | 600 | – | – |
| 2 | 1,000 | 1,500 | 2,000 | 4,000 | 1,000 |
| 3 | 3,200 | 4,800 | 6,400 | 12,800 | 3,200 |
| 4 | 9,000 | 13,500 | 18,000 | 36,000 | 9,000 |
| 5 | 25,000 | 37,500 | 50,000 | 100,000 | 25,000 |
| 6 | 60,000 | 90,000 | 120,000 | 240,000 | 60,000 |
| 7 | 110,000 | 165,000 | 220,000 | 440,000 | 110,000 |
| 8 | 200,000 | 300,000 | 400,000 | Violet Vessel 1,200,000 | – |

## 8. Boss 对策
| Boss | 效果 | 对策 |
|---|---|---|
| The Hook | 每手后随机弃 2 张手牌 | 先打大牌型；手牌里的 Steel/留牌类会被弃 |
| The Ox(6+) | 打最常用牌型钱归零 | 开打前把钱花掉，或用第二牌型 |
| The House | 第一手牌面朝下 | 先弃牌换明牌 |
| The Wall | 4x 分 | 进这个底注前多囤倍率；一手不够就别进 |
| The Wheel / Fish / Mark | 部分牌面朝下 | API 仍能读到牌就照常；读不到就先打明牌 |
| The Arm | 打出的牌型降一级 | 用第二牌型垫，主牌型留到斩杀手 |
| The Club/Goad/Window/Head | 某花色失效 | 不押单花色；打前看手里失效牌(DEBUFF) |
| The Psychic | 必须出 5 张 | Pair 流带 3 张垫牌 |
| The Water | 0 弃牌 | 直接按手牌打；靠手数 |
| The Manacle | 手牌 -1 | 无 |
| The Eye(3+) | 牌型不能重复 | 需要 4 种牌型：按分数从高到低排好再出 |
| The Mouth | 只能一种牌型 | 第一手必须是主牌型 |
| The Plant(4+) | 人头牌失效 | Abandoned 牌组免疫；否则别靠人头牌 |
| The Serpent(5+) | 每次只抽 3 张 | 每手/每次弃牌尽量少于等于 3 张 |
| The Pillar | 本底注打过的牌失效 | 小/大盲注少出主力牌；跳一个盲注 |
| The Needle | 只能出一手 | 进商店时就按「一手最大分」算够，全部弃牌用来找牌 |
| The Tooth(3+) | 每出一张牌 -$1 | 少出牌，少手数 |
| The Flint | 基础筹码倍率减半 | 靠小丑的加法/X 倍率 |
| Amber Acorn | 小丑翻面洗牌 | 顺序会乱：开打后 rearrange 排回来 |
| Verdant Leaf | 卖一张小丑前全牌失效 | 留一张便宜小丑/消耗位换出来的小丑来卖 |
| Violet Vessel | 6x(120 万) | 底注 7 起囤 X 倍率、Glass、Seltzer；有 Director's Cut 就换掉 |
| Crimson Heart | 每手随机废一张小丑 | 不靠单一核心 |
| Cerulean Bell | 强制选中一张 | 围绕被选的牌组牌型 |

## 9. 前两局犯过的错
- 没存钱：全程几乎没到 $25。
- 早期买 rental / perishable。
- 底注 5 还没有 X 倍率。
- 一手 Boss 前没算精确分，差 1 点倍率。
- Pair 流完全依赖小丑，没有行星等级兜底。

## 10. 第三局（Abandoned，死在底注 7 大盲注 143k/165k）补充
- 进 Boss 前必须有一张能用的加倍率小丑；底注 1 不带倍率跳大盲注 = 赌命。
- 两张 rental = 每轮 -$6，收入只有约 $4 → 永久负债，底注 5 之后一件升级都买不了。最多留一张 rental，且必须先有经济小丑。
- 底注 3 的 $10 Grabber、底注 4 的两次重掷($11) 是把经济打死的两笔钱。
- Blueprint + 任意 X 倍率 = 核心；拿到后立刻去凑筹码（行星、+筹码小丑、Stone/Bonus 牌），加法倍率收益很低。
- Abandoned 牌组：顺子很常见，Ride the Bus 永不重置，Devious(+100 筹码) 很强；主牌型定 Straight，行星买 Saturn。
- The Mouth：开局比较「5 手全中两对」和「5 手中 3 手顺子」，选需要次数少的；不合牌型的手可以当弃牌用。
- cash_out 后的钱数滞后一轮：本轮奖励下一次 cash_out 才到账，按 gamestate 的钱数做预算。
- score.py 的预测值每一手都和游戏实际分一致，可以直接信。

## 11. 第四、五局（Abandoned）补充
- 第四局死在底注 3 Boss（2,758/6,400）：存钱过头，只带一张 +10 倍率。底注 3 前必须有 2 张计分小丑，$25 线让位于过关。
- 第五局打到底注 8 最终 Boss（Violet Vessel），卖 Luchador 后 362,545/400,000 —— 最好成绩。
- 可行的 Pair 流：Sly + Half(出牌≤3张) + Constellation + Hologram，行星全砸 Mercury；每手出「对子+1张垫牌」循环抽牌。
- Hologram 成长来源：Standard Tag（跳盲注拿超级标准包 = +X0.5）、标准包、幻灵包 Incantation(+X1.0)/Familiar/Grim/Cryptid。底注 6 以后幻灵包优先于星球包。
- The Fool 复制上一张行星 = 再升一级主牌型。Emperor/High Priestess 都是 +2 张牌的价值。
- 底注 8 的标签：Handy Tag / Economy Tag 值得跳小盲注（+$40），用在 Boss 前最后一个商店。
- 底注 7 起就要为 Violet Vessel 留位：Luchador / Chicot / Director's Cut。格子满时 Luchador 要顶掉一张计分小丑，得提前把火力做到 10 万/手以上。
- Card Sharp（同回合重复牌型 X3）对单牌型流是最强的 X 倍率，底注 5-6 就该找，别等最后一店才看到却没格子。
- 钢铁牌留手只乘在基础倍率上（加法小丑之前），收益有限；Pair 流更该要 Glass(Justice)、Lucky、Mult 牌。
- eternal 的弱小丑（Sly/Half）会锁死格子：早期买 eternal 加法小丑要算到后期换不掉。
- API：gamestate 里 Boss 的 score 是按倍率算的，Luchador 生效后仍显示原值；实际按 1/3 算。`won` 字段不可靠，以 profile.jkr 的 wins/losses 为准。
- API：开包状态下卖牌已打补丁（sell.lua 允许 SMODS_BOOSTER_OPENED）；`save`/`load` 可在开包状态下保存并恢复。

## 12. 第六局（Abandoned，死在底注 4 Boss 11,237/18,000）
- 底注 2-3 的火力全靠 perishable/rental 桥梁（Card Sharp、Popcorn、Wrathful），到底注 4 同时到期；Gros Michel 买来第一轮就被销毁。桥梁到期前 2 轮就必须已经换上无贴纸的永久加倍率牌，不能等到期那一轮再找。
- rental Card Sharp 让每轮只剩 $3-5 收入，底注 4 时只有 $8-13，换不动血。早期桥梁优先选无 rental 的。
- 不要把两条 `play` 串在一条命令里：第一手出完手牌索引会变（这局因此打错一手）。
- Splash + Fibonacci 在 Abandoned 牌组里每手稳定 +40 倍率，但没有 X 倍率/行星时也只有 3,500/手。

## 13. 第七局 —— 首次金注通关（Abandoned），无尽打到底注 10
- 结果：底注 8 Boss Amber Acorn 419,417/400,000 通关；无尽底注 9 全过，死在底注 10 小盲注 1,995,207/2,200,000。
- 赢的路线：前期 Half Joker(闪箔)+Ice Cream 过渡 → 底注 2、3 连跳两个 Economy Tag 把钱滚到 $83 → 有钱就重掷，抓到 Hologram、eternal Card Sharp、闪箔 Ride the Bus、Swashbuckler。
- Card Sharp + 单一牌型（对子）是核心：每轮第一手打小对子「开 X3」，后面每手 X3。The Mouth 对它是白给。
- 底注 3 起 Grabber/Nacho Tong 每张都值：多 1 手 = 多一次 X3。
- Director's Cut 用 `reroll_boss`（本地新增接口）重掷 The Ox / The Eye / Violet Vessel；Abandoned 牌组碰到 The Plant 等于没 Boss。
- 蓝蜡封牌留在手里过回合 = 免费 Mercury。玻璃牌（Justice）上对子 = X2。
- 无尽模式底注 10 要 220 万起：纯加法 + 两个 X 倍率封顶约 40 万/手，要再往后需要第三个 X 倍率（Baron/Glass 牌组/Blueprint）或多彩版本。
- API：通关后游戏处于暂停（胜利弹窗），先调 `endless`（本地新增）再操作，否则请求全卡死；崩溃后从 `%APPDATA%\Balatro\3\save.jkr` 复制一份再 `load`，读档在过渡状态可能崩，用更早的那份。

## 14. 第八局（Abandoned，死在底注 2 小盲注 699/1,000）
- 底注 1 两个商店 + 一个小丑包 + 一次重掷都没出现加倍率小丑；钱只有 $2-8，到底注 2 还是 0 张小丑，必死。
- 这种开局应该：小丑包里有 Credit Card 就拿（可以负债 $20 去买第一张计分小丑）；商店里任何 $4 以内的加分小丑（Square、Hack 也行）先买，别等「好的」。
- 底注 1 别把仅有的 $4-5 花在重掷上：先买确定能加分的东西，重掷留到有 $10+ 再说。

## 15. 第九局（Abandoned，死在底注 2 小盲注 584/1,000）
- 我把 `next_round; skip` 写进同一行，误跳了底注 1 大盲注：少一轮收入 + 少一次商店。**`skip` 永远单独一条命令，先看 gamestate 确认是哪个盲注再跳。**
- 唯一小丑是永恒 Hack（只重触发 2-5），钱 $1，底注 2 小盲注就不够了。连续两局死在底注 2，问题都是底注 1 没有加倍率小丑。
- 对策：底注 1 两个盲注都要打（不跳），拿满收入去商店；第一张小丑优先「+倍率」（Jolly/Zany/Joker/Greedy 系/Half），Hack 这类条件型不算计分小丑。
- Abandoned 牌组开局最弱（没有人头牌），连续早死时考虑换 Red（+1 弃牌）或 Blue（+1 出牌）牌组。

## 16. 第十局（Red，死在底注 5 Boss The Manacle 45,220/50,000）
- Red 牌组 + 底注 1 两个盲注都打：前 4 个底注很顺（Lusty → Half → Ramen → 全息 Sly → 闪箔 Abstract → Ice Cream）。
- 死因还是老问题：计分全靠易腐/租赁小丑（Sly 易腐 5、Abstract 易腐 5、Half 租赁），一直没有 X 倍率引擎（只有 Ramen X2），钱整局都在 $12 以下，从没吃到利息，也没升过 Pair 等级。
- **Photograph 的 X2 在逐张计分阶段触发，比 Half/Abstract 等 +倍率小丑早**，所以只乘到基础倍率（约 2-5），和 +倍率体系配合几乎没用。买之前先用 `sim` 测。
- 两张租赁小丑同时持有会把钱扣成负数，负数时商店什么都买不了。租赁小丑最多同时持有 1 张。
- 底注 4 跳小盲注拿 Foil Tag 很值：易腐小丑少走一回合，下一张基础小丑免费 + 闪箔。
- 底注 3-4 有余钱时优先找 X 倍率（Cavendish、Card Sharp、Hologram、Constellation、Blueprint），而不是继续叠 +倍率；Ice Cream 这类临时筹码只是过渡。

## 17. 第十一局（Red，首次用商店顾问，死在底注 6 小盲注 56,751/60,000）
- 顾问拦下了几个陷阱（永恒+租赁 Banner、Odd Todd、Splash 租赁），也找到了 Abstract（+103%）、多彩 Gluttonous（+242%）、Green Joker。
- 体系：Banner（不弃牌 +90 筹码）+ Green Joker（每手 +1）+ Ride the Bus（出非人头牌 +1）+ Abstract + 多彩 Gluttonous。Banner 和 Green 都怕弃牌，最后一手想弃牌找三条时，弃一次就掉约 1.5k 分，结果弃不了，只能认输。
- 死因还是没有 X 倍率：底注 4 时顾问就显示「底注 8 Boss 要 97 手」，一直到死都没刷到 S 级。钱整局在 $0-20，Gluttonous 租金一共付了约 $30。
- 跳盲注拿标签效果好：Buffoon Tag（拿到 Banner）、Uncommon Tag、Skip Tag（一次 +$20，第 4 次跳）。
- 教训：「底注 8 Boss 要 N 手」在底注 4 还 >50 时，钱要留给刷新找 X 倍率（每次 $5），不要买 +5% 的小件；租赁小丑在找到替代后第一时间卖掉。

## 18. 第十二局（Red，Steam 启动 + 成就开启，死在底注 5 小盲注 12,624/25,000）
- 体系：Half + Popcorn（租赁）+ 多彩 Crazy + 永恒 Acrobat，顺子 L2。底注 4 Boss The Plant 靠「先打两手单张垫分、最后一手 A-5 顺子 ×3」赢下（14,917）。
- **Acrobat 打法有效**：先用 `best plays` 算最后一手 ×3 的分，再倒推前几手要垫多少，垫分用单张高牌（Half +20 让单张也有约 900）。
- 刷新教训：只剩 $8 时刷新了一次，之后连 $5 的小丑都买不起。**刷新后剩的钱必须还够买一张普通小丑。**
- 死因还是同一个：底注 5 小盲注 25,000，平均每手只有 3,356，没有 X 倍率引擎（Acrobat 只在最后一手生效）。顾问在底注 4 就显示「底注 8 Boss 要 119 手」。
- 结论：Red 牌组连续三局死在底注 5-6，全都是 +倍率堆到头。下一局开局就要以 X 倍率为目标：底注 2-3 起把钱留给刷新，找到 Cavendish / Card Sharp / Hologram / Constellation / Duo 系之前不买 +5% 的小件。

## 19. 第十三局（Red，死在底注 3 大盲注 4,300/4,800）
- **标签只有跳过那个盲注才拿得到。** 底注 1 小盲注挂着 Investment Tag（Boss 后 +$25），我打了小盲注，所以没拿到；金注小盲注本来就没奖励，跳过它只少一次商店。以后底注 1 小盲注是好标签（Investment / Economy / Coupon）就跳，大盲注再打。
- Coupon Tag（跳底注 1 大盲注）有用：下家商店卡牌和包全免费，拿了幻灵包 + 天体包 + 星球。
- 死因是经济：$2 时拿了租赁 Odd Todd，之后又买了租赁 Green Joker，两张租金 -$6/回合，钱从底注 2 起一直 ≤$0，商店里 Four Fingers、Crazy 等全买不起，也没法刷新。**钱 <$5 时不拿租赁小丑，哪怕顾问说 +100%；同时最多 1 张租赁（第 10 局的规则又犯了）。**
- Odd Todd + Hack 配低点数奇数牌（3、5 对子/葫芦）分数不错，但只是 +筹码，没有倍率撑不过底注 3。

## 20. 第十四局（Blue，死在底注 7 Boss The House 68,858/220,000，第 7 局以来最远）
- **经济打法见效**：每个底注都跳小盲注拿标签（Coupon → 免费商店；Skip Tag +$20；Economy Tag 翻倍 +$35），Coupon 商店里的 Hermit 把 $10 翻成 $20，Lucky A 中过一次 $20。钱从底注 3 起一直 $20-80，能刷新、买 Grabber + Nacho Tong。
- Bull（每 $1 +2 筹码）配高存款很好用，但刷新会同时扣掉它的筹码。
- Mystic Summit：每次弃牌只弃 1 张，两次弃完就 +15 倍率。
- 引擎：Card Sharp + Blueprint = 对子 X9，底注 5-7 每手 3-4 万。**Blueprint 是易腐（5 回合）**，在底注 7 大盲注后过期，分数掉 2/3，Boss 要 9 手只有 7 手。易腐 X 倍率要算好过期时间：过期前一定要找到永久替代，或者把它留到底注 8 再用。
- **Card Sharp 的启动手必须和后面重复的牌型一样**：这局最后打成了「高牌」启动，后面的对子都没 X3。
- 顾问 bug 已修：新小丑会插在 Blueprint 和它复制的小丑中间，估值严重偏低。

## 21. 第十五局（Blue，死在底注 4 小盲注 7,333/9,000）
- 标签拿了很多：两次 Polychrome（免费多彩 Hologram）、Coupon + Rare（免费 Trio、Crafty、两张星球）。但底注 3 小盲注和大盲注都跳了，少了两次商店和约 $10，钱一直在 $5 左右，没法刷新，Hologram 也只加到 X1.25。
- **规则：每个底注最多跳小盲注，大盲注要打（拿钱 + 商店）**，除非标签本身就是钱（Economy、Skip 后期）。第 14 局就是这么打的，钱一直健康。
- 弃牌连续操作时，第二次之前要重新看手牌：手牌会重新排序，按旧编号弃掉了对子里的牌。
- 体系太散：Even Steven、Crafty（同花）、Trio（三条）、两对各要各的牌型，没有一个牌型能稳定打出。买小丑时要围绕一个主牌型。

## 22. 第十六局（Blue，死在底注 8 Boss Verdant Leaf 259,034/400,000，Blue 最远）
- 体系：Spare Trousers（两对 +2/次，涨到 +38）+ Abstract + Mystic Summit + 永恒 Throwback（每跳一次 +X0.25，最后 X3.25）+ Ramen X2→X1.78，两对 L5。每个底注跳小盲注，钱一直 $27-60。
- **Throwback 是跳标签打法的 X 倍率**：跳 9 次 = X3.25。规则「只跳小盲注」不变，但有 Throwback 时多跳一次也有价值。
- 一手 Boss（The Needle）：先用弃牌钓第二个对子，再弃 1 张开 Mystic，两对 63k 刚好过 60k。
- **The Ox（打出最常用牌型时钱归零）**：全程打单张高牌（Mystic + Throwback 下单张也有约 4.8 万），5 手 24 万过 22 万，钱一分没丢。
- **Verdant Leaf**：必须在 Boss 里卖掉一张小丑。卖了 Abstract（还连带少 1 张小丑的倍率），平均每手只剩约 5 万，40 万需要 8 手。
- 底注 8 小盲注挂 Boss Tag（会自动重掷 Boss，可能换成 Violet Vessel）→ 没跳，打了；大盲注 30 万跳了拿 Handy $37 + Throwback。
- 死因还是 X 倍率不够：底注 6 起顾问一直显示「底注 8 Boss 要 7-8 手」。底注 5-7 的商店刷了约 10 次，只出现过 Driver's License、Stencil（不适用）。**到底注 6 还是 +倍率体系时，要把钱集中花在刷新上（底注 6-7 每个商店刷 3-4 次），利息不再重要。**
- 漏掉的：底注 8 第一次刷出 foil Ride the Bus（+7%），我继续刷没买；Negative Tag 跳了，但下个商店没出负片小丑（原因不明）。
- **Ray 指出：死的时候手里还有 $50。** 打不过的时候钱就该花掉：底注 5 起顾问显示「底注 8 Boss 要 >5 手」就别再保 $25 利息，按底注留底（5: $25 / 6: $15 / 7: $8 / 8: $0），其余全部刷新、买包找 X 倍率。顾问现在会打「⚠ 钱该花了」。
- **底注 8 别为钱标签跳大盲注**：跳过之后直接进终局 Boss，中间没有商店，拿到的钱（Handy $37）完全没用。底注 8 的大盲注要么打（多一个商店），要么跳只为 Throwback 这种直接加分的效果。

## 23. 第十七局（Blue，死在底注 5 大盲注 24,037/37,500）
- 全程没钱：$0-9，一次利息都没吃到，底注 4 后就没法刷新。前期为了过盲注把钱全花在过渡小丑上（Hanging Chad、Green、租赁 Card Sharp、Banner）。
- **Ceremonial Dagger + Egg 有效**：Dagger 放在 Egg 左边，选盲注时吃掉 Egg（卖价 $20）→ 永久 +40 倍率。**吃完立刻把 Dagger 挪到最右边**，不然下次会吃掉右边有用的小丑。
- 但为了买 Dagger 卖掉了 Card Sharp（X3，剩 2 回合）和 Banner，之后整局没有 X 倍率，底注 5 每手只有约 5 千。
- ~~商店类标签没生效~~ **已查清并修好（12-07）**：标签效果其实生效了，但要等约 1 秒的标签动画播完才落到牌上（变版本、价格改 $0），`cash_out` 返回得太早，我看到的是原价。第 17 局 Uncommon 标签送的就是那张显示 $5 的 Loyalty Card；第 16 局 Negative 标签的 Jolly Joker 还没变负片就被我刷新掉了。现在 `cash_out`/`reroll` 会等标签触发完才返回。商店类标签可以放心跳。
- **钱 <$10 时不跳大盲注**：底注 4 为了 Uncommon 标签跳了大盲注，标签没生效，还少了一次过盲注的钱。

## 24. 第十八局（Blue，死在底注 7 Boss The Mouth 129,292/220,000）
- **领钱 bug（已修，12-07）**：`play` 判断「结算完成」时，有时会被上一轮残留的领取按钮骗过，我马上领钱，结果领到的是**上一轮**的金额，这一轮的金额（包括 Investment Tag 的 $25）被覆盖丢掉。之前记的「领钱后显示的钱滞后一轮」就是它。存档里 `current_round.dollars=32`、实际只到账 $8 证实了这一点。现在 `cash_out` 会等本轮结算的最后一行写完再领，已连续 3 次验证到账金额正确。**之前每局长期没钱，有一部分是这个 bug 造成的。**
- **Marble Joker + Hologram 很强**：Marble 每选一次盲注往牌组加一张石头牌，Hologram 每加一张牌 +X0.25；再加上标准包（每个 $4 = +X0.25），Hologram 到底注 7 已经 X6。这个组合下**要打小盲注**（跳过就少一次成长），跳大盲注只为钱标签。
- 石头牌没有点数、没有花色，+50 筹码，和 Raised Fist 配合好：打出石头牌和低点数牌，把高点数牌留在手里。
- 问题：小丑全是永恒（Misprint、Marble、Fist、Steel），顾问只能拿 Hologram 去换，后面什么都换不了；Marble 是永恒租赁，每回合 -$3，钱整局 $0-6。**永恒租赁小丑只在引擎核心时才拿，而且要尽早留出可卖的位置。**
- **The Mouth（整回合只能打一种牌型）选高牌，不选对子**：有石头牌时高牌每手都能打 4-6 万，对子要靠运气凑。这局锁了对子，最后两手凑不出对子直接输；按高牌算，5 手大约 25 万，能过 22 万。顾问不知道 The Eye/The Mouth 的限制，这两个 Boss 要自己算。

## 25. 第十九局（Blue，死在底注 7 Boss The Needle，一手需 110,000）—— 一次性整理后的第一局
- 新工具都验证可用：`skip` 等标签落地（Meteor 包直接返回已发好的 5 张）、Boss 限制（The Psychic 只给 5 张出法）、`rollfor`、Constellation 星球估值、开包时 `use`。
- 体系：Misprint + Ramen(租赁) + Constellation(X2.2，星球 9 张) + Banner/Throwback(X2.25) → 底注 7 平均 3 万/手。Vagabond（钱 ≤$4 出牌送塔罗）在穷的时候很好用：High Priestess、Fool、Empress、Magician、Devil、Strength 全是它给的。
- 死因：The Needle 一手要 11 万，平均手只有 2.4 万。Rare Tag 给的 The Trio(X3) 是唯一能到的路线，但普通三条还要 Misprint 摇到 23，挖了两次弃牌也没凑出三条。
- **底注 7 的 Boss 在进底注 7 时就能看到**：是 The Needle 时，底注 7 两个商店要按「单手 ≥ 目标的概率」买（顾问现在会打印），Misprint 这种随机倍率在单手 Boss 里不可靠。
- 钱整局 $0-7：两张租赁（Ramen、Throwback）每回合 -$6。
