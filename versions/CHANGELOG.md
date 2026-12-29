## 2026-12-30　二十二轮：Zenodo 元数据对标《启封》加厚（只改元数据，DOI 与文件不变）

- **描述**（`description`）：5,326 → **11,543 字符**（中文十段 2,469 汉字＋英文十段；对标《启封》13,670 字符／2,026 汉字）。中文十段：中文摘要／核心主张／结构（七部分 28 章的章号与章题、每部分 hub、前置 5 后置 5、附录 A–F 内容）／读法（四条路线到章＋六问＋三步）／证据与可复现读数（P1 60 条三档 34／23／3 与三条 N/A 经典、四份预印本、未核 19 条与 15 条禁写、梯队六级 12 锚点三处 N/A、接口 11 行、S1–S8 各算什么与关键数、五桥未标定、四道关）／本版（首版＋收尾七项）／诚实纪律／边界（悬置三域＋已知缺口逐条）／交付包（416 页 A4、618 页 B5 等）／版本与系列（两个 DOI、第十五册、不合并）。英文十段一一对应；`*` 计数 0。
- **keywords**：18 → **53 条**（中文 40＋英文 13；对标《启封》51 条）；**subjects**：4 → **12 条**；**related_identifiers**：5 → **13 条**（GitHub 仓、工作区、真空球／守墓／启封／注意力的主权／错位的时间／遗忘的边界／区分的语言／涌现的临界／心灵的分岔／热点的账单 十章 references、自身概念 DOI 为 isVersionOf）。
- **API 实况（如实记）**：本 Zenodo 实例把 PUT 的 `subjects` 落成 legacy `keywords`（直接给 `keywords` 会被丢）；本轮按《启封》同一路径写，最终记录 **keywords 53、subjects 空、related 13、description 11,543 字符**——与《启封》（keywords 51／subjects 0）同形。
- **方式**：按 AGENTS §7 的「已发布记录改元数据」流程（POST /draft → PUT → POST publish），**未产生新版本、DOI 未变（10.5281/zenodo.25764093）、文件 14 个未变**。

## 2026-12-30　二十一轮：css 同步《启封》最新版（错误记忆纠正）；Zenodo 首版发布；GitHub 收口

- **错误记忆纠正（表格 C.3 式：原写法—现写法—触发证据）**
  | 原写法 | 现写法 | 触发证据 |
  |---|---|---|
  | `docs/HANDOVER.md` 装置清单「`assets/css/*`（复制真空球）」；CHANGELOG 二十轮「本仓 css 抄自《真空球》旧版、缺《启封》12 月两处」 | **`assets/css/*` 已整体同步《启封》（memory-reconstruction）最新版**（`paper.css`／`book.css`／`ereader.css`／`extra.css`；`paper.css` 另留本作摘要多段两行）；新书初始化一律从最新仓复制，勿抄旧版 | 2026-12-30 用 `diff` 比对三仓 css：settlement 与启封差 5／26／7 行（缺 `extra.css` 与 B5 封面四行）；同步后差 0（`paper.css` 只剩本作自有的 `.abp` 两行） |
- **Zenodo 首版发布**：记录 **25764093**；版本 DOI **10.5281/zenodo.25764093**；概念 DOI **10.5281/zenodo.25764092**；14 个文件（release 13 件＋CITATION.cff）；发布前断言通过（license／keywords／creators／related 非空；description `*` 计数 0；version=2026-12-29；全部文件 completed）。发布用 `_zenodo/publish_settlement_time.py`（草稿→预留→回填→上传→发布）。
- **回填**：`CITATION.cff`（`doi`）、`README.md`（本版／概念 DOI＋发布状态）、`.zenodo.json`（notes）、`docs/RELEASE-NOTES.md`（2026-12-29 发布节）、`_zenodo/registry.json`（unpublished 行：状态＝已发布、记录ID 25764093、版本／概念 DOI）、`_zenodo/draft_settlement-time.json`、`_zenodo/published_settlement-time-2026-12-29.json`。
- **元数据实况（如实记）**：本 Zenodo 实例的 v2 API 在 PUT `subjects` 时丢弃该字段（试过 `[{"subject":…}]` 与 `[{"term":…}]` 均回 0；已发布记录 25302895 的 subjects 亦为旧界面入口所置）；`rights` 被映射为 `license:{id:cc-by-4.0}`（已在）；`keywords`（4 条）与 `related_identifiers`（5 条）已存。**四类断言按 `rights or license` 与 `subjects or keywords` 计**，不做假报。
- **产物**：印刷版 416 页 A4、电阅版 618 页 B5；封面 1.00 满版、正文 11.8pt。
- **元数据订正（发布后，不改 DOI、不发新版本）**：`.zenodo.json` 描述原写「未发布；无 DOI」→ 已改为已发布并附版本／概念 DOI；按 AGENTS §7 流程（POST /draft → PUT → POST publish）提交，`doi` 与 `conceptdoi` 未变、文件 14 个未变。
- **GitHub 收口**：about（description／homepage＝版本 DOI／topics 8 个）；tag **2026-12-29**；**一个 release**（`2026-12-29 首版 · 结算`，13 个 ASCII 资产，含工作台 `settlement-time-station.html`）；tag 1／release 1。

## 2026-12-30　二十轮：三处修（封面不满版／目录跳转／内容提要太短）

- **根因与修法（封面未满版、整册被缩放）**：本仓 `assets/css` 抄自《真空球》旧版，缺《启封》12 月加的两处：`assets/css/extra.css`（`table.nat th{white-space:normal}`、`pre{pre-wrap}`、`img{max-width:100%}` 等——宽表把版心撑破，Chrome 把整册缩到 0.93，封面跟着缩成 93%、正文字号 11.8→11.0）；`ereader.css` 缺 B5 封面规则（`@page :first{size:B5}`、176×250mm）。**已补齐**（拷入 `extra.css`；`ereader.css` 追加 4 行）。修后：封面覆盖 **1.00×1.00**（A4 与 B5 均满版）、正文字号 **11.8pt**；印刷版 386→**416 页**，电阅版 369→**618 页**。
- **目录跳转（重复 id）**：前置「导论一.1」「怎么读二.1」「路线图四.1」用 `id="sec1-1"／"sec2-1"／"sec4-1"`，与第 1／2／4 章同 id；Chrome 命名目标取第一处 → 目录里 1.1／2.1／4.1 跳到前置。**已改**（`front_intro` sec1-* → `secI-*`；`front_howto` sec2-* → `secH-*`；`front_roadmap` sec4-1 → `secR-1`）；重建后重复 id 0 个，`1.1→p29`、`2.1→p40`、`4.1→p66` 正确。
- **内容提要太短**：`source/book.json` 的 `abstract` 由 173 汉字改为 **879 汉字**、四段（问题与起点／骨架与四件事／结构与去处／纪律与不做什么），照《启封》口径（启封 677）；版面成 `abstract-page` 四段 `<p class="abp">`。
- **链条重跑**：`build.sh` → `release.sh`（print 416 页 A4／ereader 618 页 B5）→ `publish_viz.py`（33 件）→ 印刷版 PDF 入 `作品集/研究纲领（4本）/`（8.2 MB）→ `registry.json` unpublished 说明页数改 416／618 → `make_catalog.py`（38 卡；结算显示「416 页 · 未发布」）→ release MANIFEST／SHA256SUMS 补回 `结算.html`（108 文件）。
- **封面重绘（贴合主题）**：旧封面是「三圈＋斜线＋時」的通用装饰，换成与本书主题对应的两件图形——右上「不对易小方」（两条路径 π∘x 与 x∘π 终点不同，标 Δ；一条实线一条虚线，终点一金一红）；右下「锚点密度」刻度线（密→疏，下标 a = dN/dt）；金线缩短到 x=500 不再与刻度相撞。
- **校验**：lint 0 error / 0 warn；validate.sh 通过；epub_audit ok；复测：封面覆盖 1.00×1.00，正文字号 11.8pt（印刷）／12.0pt（电阅）。

## 2026-12-30　十九轮：工作台做成并投放；发布包；registry 草稿行；作品集同步

- **工作台**：`assets/settlement-time-station.html`（942 KB；28 章／5 个沙盘／5 条裁决 F1–F5／卡片）；生成：`make_station.py` 的 BOOKS 加 `settlement-time`（`_series/tools/make_station.py`），`learn_labs.py` 加 `LABS["settlement-time"]`（桥③ tempo=a/b、桥⑤ u_c 阈值、桥② η 层数、桥④ δ 尖峰、[失配/耗散/容量/换序] 四选项）。
- **为工作台裁决页**：`source/appendix_d.html` 表 D.1 表头改为「线号｜命题｜对应章｜否证口（看到什么就撤）｜状态」，五行加状态「未触发」（值不变，只多一列）；于是裁决页读出 F1–F5 五条。
- **投放**：`publish_viz.py` 的 BOOKS 加 `settlement-time`，中文名映射加「结算」→ 33 件投放；`工作台/结算.html` 与 `release/结算.html` 已落（1.45 MB）。
- **发布包**：`bash scripts/release.sh` 生成 `release/`（print.pdf 8.0 MB、ereader.pdf 7.7 MB、epub 1.3 MB、html、md、markdown.zip、cover.svg、MANIFEST、SHA256SUMS），并自动补 MANIFEST 与校验。
- **实测页数**：印刷版 **386 页 A4**；电阅版 **369 页 B5**。
- **作品集同步**：印刷版 PDF 复制到 `李毅芃作品集/研究纲领（4本）/结算：主观时间的长度与厚度——低熵开放有限体的变分纲领.pdf`；目录文件夹 `研究纲领（3本）` → `研究纲领（4本）`；`_zenodo/registry.json` 的 `unpublished` 追加草稿行（册「第十五册（系列之外）」、状态「未发布（2026-12-29 立项与首版完稿；2026-12-30 收尾；无 DOI）」、记录ID/DOI 留空）；`make_catalog.py` 重生成 `作品总目录.html`（38 张卡片；题头「四部研究纲领（《真空球》《守墓》《启封》《结算》）」；结算卡片显示「386 页 · 未发布」＋工作台 →＋PDF →）。
- **注意**：`unpublished` 行是**草稿**（无 DOI、无记录 ID）；works 计数未变（仍 26 件）；未发布。

## 2026-12-30　十八轮：发布前本仓准备＋git 初始化

- **README.md 收口**：去掉旧的「3 章／1 部分／5,727 汉字」；改为完稿状态（7 部分 28 章＋附录 A–F＋前置后置各 5 件；正文 189,972／全书 212,920 汉字）；结构表补 `SOURCE-COVERAGE`、`CHAPTER-KIT`、`CHAPTER-BRIEFS`、`unverified_numbers`、`sim_settlement` S1–S8；新增「发布状态」一节（未发布、无 DOI、未入 registry `works`、未入合集；`.zenodo.json` 为草稿）。
- **`.zenodo.json` 草稿**（新建；元数据就绪，**不含 DOI**）：RDM 形态＋legacy 同写（`rights`／`subjects`／`languages`／`publisher`／`resource_type`＋`license`／`upload_type`／`keywords`）；`description` 含中文十段＋英文，`count("*")==0`（断言通过）；`publication_date/version = 2026-12-29`；`related_identifiers` 指 GitHub 仓库与工作区。
- **`CITATION.cff`**：加 `repository-code`（无 DOI 字段，未发布）。
- **`校对清单.md`**：发布前本仓准备打勾；待办改为「GitHub 远端创建」「发布」两条。
- **秘密扫描**：本仓无 token／credential（`.gitignore` 已排 `output/`、`release/`、`.env.build`、`__pycache__/`）。
- **git／GitHub**：本地 `git init -b main`；提交 `90c2b68`「结算 2026-12-29 首版完稿：七部分 28 章＋附录 A–F＋前置后置各 5 件」（96 个文件入库；`output/`、`release/`、`.env.build`、`__pycache__/` 已 ignore）；远端 GitHub 仓库 **lyp0746/settlement-time** 已创建（public），`main` 已推送并跟踪 origin。

## 2026-12-30　十七轮：前置 5 件＋后置 5 件写齐；FRONT/BACK 填齐；装置完整

- **十件回稿**：front_preface 1,384 汉字（4 节／表 0.1）／front_intro 1,267（5 节／表 1.1）／front_howto 1,057（4 节／表 2.1、2.2）／front_terms 974（表 3.1 37 符号＋1 同名行、表 3.2）／front_roadmap 822（1 节／表 4.1）；back_epilogue 671／back_postscript 568／back_glossary 1,931（表 6.1 40 条）／back_series 489（表 5.1）／back_references 1,280（表 7.1，13 组）。
- **验收**：`lint --item settlement-time` **0 error / 0 warn**；`validate.sh` 通过；`epub_audit` ok；**epub 52 条**（前置 5＋28 章＋结语/后记/术语表/本系列/参考文献＋附录 6）；产物体积 html 1.1 MB／pdf 8.0 MB／md 869 KB。
- **主控补**：`build_config.py` 的 FRONT 填 5 件（总纲→导论→怎么读→术语与符号→路线图）、BACK 填 5 件＋附录 6 件（结语→后记→术语表→本系列→参考文献→附录 A–F）。
- **核对**：计数写法 0 处（无「全书 N 章/部分/本/件」）；15 条未核数字 0 命中；禁词 0；仓内路径只在总纲 〇.1 出现（source/、data/、analysis/，按体例允许）；每条带等级；三条经典标「题录已核，摘要 N/A」、四条预印本标 C；总纲含叙事时间线 2026、快照 2026-12-29／30、原始快照位置。
- **裁决**：① back_glossary 40 条（多的一条「主观时间率的五项因子」与 A.5／ch03 表 3.4 同源）**保留**；② back_references 用 **13 个主题组**（登记表内部 18 组含「(五轮)(追加素材)」过程标签，不入正文），**保留**。
- **全书汉字**：正文 189,972 ＋ 附录 12,505 ＋ 前置 5,504 ＋ 后置 4,939 ＝ **212,920**。
- **外部提醒**：整仓 lint 现报 5 warn，全部在别的仓（HarnessEcology 3、SleepingResidue 2，均为「旧于正文」类），与 settlement-time 无关。
- **未做**：发布/DOI/registry/合集/AGENTS。

## 2026-12-30　十六轮：支撑章增厚（7 章）＋附录 A–F 写齐

- **增厚（不改章号、不改节号）**：ch03（7,549）／ch05（7,203）／ch08（7,724）／ch09（7,383）／ch13（7,503）／ch18（7,506）／ch19（7,377）；新增表 3.4／5.4／8.4／9.4／13.4／18.4／19.4／19.5。正文合计 **189,972 汉字**。
- **G1–G11 与五部点名作品入正文**（逐项 grep 通过）：G2 主观时间率五项乘积、G9 时间是先验（ch03）；G4 学习通过标准（ch05）；G7 场景切换频率操作化＋「不要用时间比」、G8 专家/域外（ch08）；G5 五环链条（ch09）；G10 智能定义、G11 种群智能（ch13）；G6 编码方案（ch18）；G1 九类机制、五部点名作品（ch19，均标「原素材点名，细节未核，C」）。
- **附录 A–F 已写**（28 节／12 表／**12505 汉字**；单节最大 637 字 ≤1200；无 div.eq）：A 3162、B 1783、C 1621、D 1496、E 2223、F 2209。G3→B.5、G13→C.6、G12/G14→F.6、统摄性→E.8；十五条未核数字只在 F.3 登记。
- **主控补**：`build_config.py` 的 BACK 填附录 A–F 六件（FRONT 仍空）；E.1 第 8 行回改为与第 27 章表 27.1／`interface_map.csv` 一致（含《错位的时间》《谁在切时间轴》）；**B.5 的表 B.3 保留**（附录体例允许每节一表）。
- **验收**：lint **0 error / 0 warn**；`validate.sh` 通过（parts 7／chapters 28）；`epub_audit` ok；产物含附录（epub 42 条；html 968 KB／pdf 7.6 MB／md 823 KB）。
- **并行写入说明**：受控报告称 `docs/SOURCE-COVERAGE.md`／`STRUCTURE.md`／`parts.json` 在 00:46 被另一进程改写——那是**主控自己**在标 hub 与写审计（不是冲突）。
- **同源表清单**（后续改一处须改两处）：表 3.2／5.4／9.4／18.4／19.1／19.4／19.5／25.3／27.1 与附录 A/B/D/E 同源。
- **未做**：前置 5 件与后置 5 件（FRONT 仍空）；发布/DOI/registry/合集。

## 2026-12-30　十五轮：素材覆盖审计（正文 28 章已齐；无正文改动）

- 新增 `docs/SOURCE-COVERAGE.md`：把 `docs/SOURCE-EXTRACTION.md` §1–§10 与追加素材逐条对到 28 章（关键词全量重查）。
- 结论：**主干全部写入**；**14 条素材未进正文**——2 条有意登记为 N/A（U15 稳定 15 年、U16 十五分钟的梦＝数天）、1 条有意留空（五部点名作品，展示层未核不点名）、**11 条确认漏写**（G1 九类时间体验机制／G2 主观时间率五项乘积／G3 公开资源线索／G4 学习通过标准／G5 高频切换→扫视→采样率→瞳孔→锚点重置链／G6 文学编码方案（五维＋Kappa＋LLM 初标）／G7 梦场景切换频率的操作化＋「不要用时间比」／G8 专家域内标记数↑与域外异常检测↓／G9「时间是先验」／G10 智能＝适应力改变速度＋极化降低智能／G11 种群智能（交流比数量重要）／G12 死亡数据库／G13 心理学时间实验「跳楼」质疑／G14 统摄性＋八十年等待思想实验）。
- **枢纽章评估**：三本实测——《守墓》5 章打 `hub:true`，《启封》《真空球》不用 hub；`hub` 字段 lint/bookkit 不读。本作 `hub` 全 false（同《启封》），已有合看位：ch3／ch22–24／ch25／ch26／ch27／ch28。**建议不新加**（会动 28 章编号与全部交叉引用）；要「九问」型用法则放前置「怎么读」与后置「阅读指南」。
- 下一轮计划：附录 A–F（对得上 A 8／B 1／C 6／D 57／E 46／F 39 处悬空引用）＋G1–G14 落点＋枢纽章决定＋前置/后置 5＋5。

## 2026-12-29　十四轮：第七部分（边界与收束）回稿验收通过（ch25–ch28）——正文 28 章写齐

- **回稿**：`ch25.html`（6,560 汉字／10 节／3 表）、`ch26.html`（6,295／10／3）、`ch27.html`（7,111／10／3）、`ch28.html`（6,708／10／3）；`parts.json` 追加第七部分（desc 36 字、intro 352 字、summary 189 字）。
- **正文合计**：7 部分 28 章，**184509 汉字**；28 章×3 表＝84 表。
- **验收**：lint **error 0 / warn 0**；`validate.sh` 通过（parts 7／chapters 28；禁词 0）。
- **标注**：「（等级…）」57／55／76／72；溯源 13／11／12／18；禁词 0；仓内路径 0；N/A 32／10／1／26。
- **硬事实核**：ch25 反例台账 12 行照各章原样（Schönauer n=77；O'Connor n=206；Bäuml 5 实验／Abel 4 实验；Helps 25/29/36；Turel 两支；Suddendorf & Corballis；Jelbert；三处 N/A；三条摘要 N/A；十五处数字 N/A；五桥与 η 缺口）；ch27 接口表 **11 行逐行照录**（功能一律中文名，未借别作字母）；ch28 悬置域三条（物理时间本体／痛死／丰裕与掀桌子）＋缺口接手表 7 行全 N/A。
- **口径**：`没有反例` 4 处、`已完备` 6 处、`已收束` 7 处**全为否定式引用**；ch28 不写死章节数；收束回到第一句。
- **主控修正（1 处事实）**：ch27 接口表第 3 行括注原意（粗码「2C 带」＝去程与回程各付一次，带宽按两倍成本计）被受控改写为「码长加倍则带宽加倍」——**语义不准**，已改回「去程与回程各付一次，带宽按两倍成本计」（2 处，datasrc 同改），并记为**待作者裁决**：是否接受「把对方符号改写成中文名」这一做法（若要求逐字照录，则与「不借字母」冲突）。
- **遗留**：附录悬空引用 **A 8／B 1／C 6／D 57／E 46／F 39 处**；前置/后置未补。

## 2026-12-29　十三轮：第六部分（形式化与最小模型）回稿验收通过（ch22–ch24）

- **回稿**：`ch22.html`（6,493 汉字／10 节／3 表）、`ch23.html`（6,234／10／3）、`ch24.html`（6,378／10／3）；`parts.json` 追加第六部分（desc 40 字、intro 323 字、summary 203 字；sections 逐字一致；前五部分未改）。
- **验收**：lint **error 0 / warn 0**；`validate.sh` 通过（parts 6／chapters 24；禁词 0）。
- **体例**：11 项元件三章全齐；define／box-ledger／借用边界齐；`div.eq` 0；r11 无重名。
- **标注**：「（等级…）」62／62／65 次·章；溯源 13／14／11 次·章；禁词 0；仓内路径 0；别作名称 0；**「模型值不是读数」5／8／18 处**；「未标定」5／11／1 处；N/A 0／17／9。
- **硬事实核**（数字逐条对 `analysis/results/sim_settlement.txt`）：S1 0.062/0.250/1.000/4.000；S2 0.5–10；S3 1.46→1.00、0.06→0.97、2.7τ；S4 0.018/0.116/0.509；S5 u_c=0.40；S6 0.368/0.135/0.363/0.006/0.575/0.77/0.90/0.01；S7 1.11…100.0/∞；**S8 β_c≈0.200、阈值 β+λ=0.250、|m*|=0.315（v=0）／0.225（v=0.3）**；桥① 全式（含 h·m，h=0）与阈值 r=0 照写。
- **纪律**：表 23.1 末栏五行全为「C 级草稿」；表 23.3 五行「未标定 → N/A」；表 24.2 能给四种／绝不给五条红线（含「跨物种读数」）；「模拟证明」4 处、「证明了」1 处、「一统一切」2 处**全为否定式引用**；ch24 明写不引外部数字（外部只在 ch22–23 挂 Clark 2013 与 Block & Zakay 1997，均 B 摘要级）。
- **遗留**：附录悬空引用 **A 8／B 1／D 47／E 37／F 35 处**（新增附录 B 1 处）；前置/后置未补。

## 2026-12-29　十二轮：第五部分（文学艺术）回稿验收通过（ch18–ch21）

- **回稿**：`ch18.html`（6,773 汉字／10 节／3 表）、`ch19.html`（6,243／9／3）、`ch20.html`（6,709／10／3）、`ch21.html`（6,562／10／3）；`parts.json` 追加第五部分（desc 34 字、intro 321 字、summary 201 字；sections 逐字一致；前四部分未改）。
- **验收**：lint **error 0 / warn 0**；`validate.sh` 通过（parts 5／chapters 21；禁词 0）。
- **展示层纪律（本部分特查）**：四章均写明展示层／报告层；`证明了` 5 处、`统一文学` 2 处**全为否定式引用**；无「这验证了」；表 18.1 共识四条**全记「未过，N/A」**；表 19.1 五类示例只写类型对应（3 处「细节未核，C」、2 处「示例待核」），**无情节／页码／引文编造**；Hogan 2003 按 C 二手、Menninghaus 2019 按 C、Koopman 2016 按 B（n=142）、Schoeller & Perlovsky 2016 按 C。
- **标注**：「（等级…）」56／52／50／55 次·章；溯源 14／34／13／14 次·章；禁词 0；仓内路径 0；别作名称 0；N/A 11／1／9／1。
- **数字**：Fosse 2001（9 人／88 报告／74%／86%／36-24-17-11-10%）在表 20.3 照录；Phan 2003（8 名）与 Koopman（142）照录；U17／U18／U19 只写「模型形状」或 N/A，S6 表（20.1）双标。
- **主控小改**：`source/ch19.html` 一处错字 `不等干` → `不等于`（1 字，语义不变）。
- **遗留**：附录悬空引用 **A 5／D 41／E 34／F 31 处**；前置/后置未补。

## 2026-12-29　十一轮：第四部分（谱系与相变）回稿验收通过（ch13–ch17）

- **回稿**：`ch13.html`（6,792 汉字／10 节／3 表）、`ch14.html`（6,801／10／3）、`ch15.html`（6,224／9／3）、`ch16.html`（6,667／10／3）、`ch17.html`（6,284／9／3）；`parts.json` 追加第四部分（desc 32 字、intro 344 字、summary 175 字；sections 逐字一致；前三部分未改）。
- **验收**：lint **error 0 / warn 0**；`validate.sh` 通过（parts 4／chapters 17；禁词 0）。
- **体例**：11 项元件五章全齐；define／box-ledger／借用边界齐；`div.eq` 0；r11 无重名（13.4 节题避开 `<` 原字符）。
- **标注**：「（等级…）」54／42／46／44／47 次·章；溯源 16／16／15／32／17 次·章；禁词 0；仓内路径 0；别作名称 0；N/A 29／12／12／12／11 处。
- **硬事实核**：表 13.1 六级与 `data/animal_meta_ladder.csv` 逐级一致（0 蚂蚁／1 狮子／2 虎鲸／3 猪狗海豚／4 黑猩猩乌鸦／5 人类；**三处 N/A 照实**；乌鸦「作者明确无合作认知」、猪「仅综述」、人类「阈值 η_c 无文献」）；η 明写「不是读数」（10 处）；第 14 章「尚无令人信服的 MTT 证据」且**不写「动物没有时间」（3 处全为否定式）**；第 15 章 0 宿命句；第 16 章「缺的是基因层」＋明写**不是「没有时间表示」**（1 处为否定式）；Rolla 2026 C/B−（哲学·不当实证）；Garikaparthi 2026 C 预印本（4 实验/68 任务/4 模型族/4–7×、排序≤随机、事后差一个数量级、多步 agentic 5–10×，并注「非 hippocampal replay 一类生理量」）；第 17 章 S1（8 天/7 次/4 基准/reward hacking 55%↓）与 Wu 2026「尚未确立不受限或可靠加速」照录，写法为「不写『AI 已实现完全 RSI』（2 处否定式）」。
- **禁数字**：U02／U13／U14／U15 一条未写（ch16 的「5–10 倍」是 Garikaparthi 预印本的自估时长，已注明非生理量）。
- **决定**：表 13.2、表 15.2（S7）示意值保留（datasrc 与紧邻句双标「示意（C），模型值不是读数」）。
- **遗留**：附录悬空引用 **A 5／D 32／E 26／F 27 处**；前置/后置未补。

## 2026-12-29　十轮：第三部分（环境耦合）回稿验收通过（ch09–ch12）

- **回稿**：`ch09.html`（6,799 汉字／10 节／3 表）、`ch10.html`（6,322／9／3）、`ch11.html`（6,326／9／3）、`ch12.html`（6,555／10／3）；`parts.json` 追加第三部分（desc 29 字、intro 348 字、summary 208 字；sections 逐字一致；前两部分未改）。
- **验收**：lint **error 0 / warn 0**（r11 已由受控在节题带本章词避过）；`validate.sh` 通过（parts 3／chapters 12；禁词 0）。
- **体例**：11 项元件四章全齐；define／box-ledger／借用边界齐；`div.eq` 0。
- **标注**：「（等级…）」45／40／43／47 次·章；溯源标签 19／16／18／14 次·章；禁词 0；仓内路径 0；别作名称 0。
- **口径**：`先验消失` 8 处、`定向反应` 4 处、`单方向` 5 处、`打断` 32 处——**全部为否定式/对照式引用**；第 9 章写死两时相与「校准基线被劫持、权重下降」；第 10 章写死「不是打断，是进不去」并把任务表现列为反例；第 11 章把语义降权挂在 u 上；第 12 章明写 Bianchi 2012 是睡眠时量估计**不是**恢复时间。
- **数字**：表 9.2 五条证据逐条带 n／方向／边界／等级（Yang & Liu 344 三研究；Turel 2017 n 未取到且注明 Facebook 非短视频；Turel & Cavagnaro 415；Jiang 158/525；Vinci 理论）；Hancock 时间效应量「未给」按 N/A；Salamé & Baddeley 1982 按 C 教科书级；Springer 2025 按 C 方案（不写疗效）。
- **决定**：表 9.1／10.1／11.3／12.2 的示意值**保留**（datasrc 与紧邻句双标「示意（C），模型值不是读数」）；同 `CHAPTER-KIT` §3。
- **遗留**：附录悬空引用 **A 4／D 22／E 16／F 21 处**；前置/后置未补。

## 2026-12-29　九轮：第二部分（现象谱）回稿验收通过（ch04–ch08）

- **回稿**：`ch04.html`（6,644 汉字／9 节／3 表）、`ch05.html`（6,570／9／3）、`ch06.html`（7,113／10／3）、`ch07.html`（6,768／9／3）、`ch08.html`（6,936／10／3）；`parts.json` 追加第二部分（desc 35 字、intro 346 字、summary 187 字；sections 逐字一致；第一部分原样写回未改）。
- **验收**：lint **error 0 / warn 0**（中途 r11「跨 6 章同名小节」已由受控改名消除）；`validate.sh` 通过（parts 2／chapters 8；禁词 0）。
- **体例**：11 项元件三章全齐；行文件 define／box-ledger／借用边界各 1；`div.eq` 0。
- **标注**：「（等级…）」44／47／52／48／57 次·章；溯源标签 20／23／22／23／20 次·章；禁词 0；仓内路径 0；别作名称 0；年份 18／25／27／16／27。
- **硬事实核**：Fosse 2001（9 人／88 报告／74%／86%／36-24-17-11-10%）、Erlacher 2014（5/8/8；计数 10/20/30 与清醒相当；运动任务更长）、LaBerge 2018（7 名／6 名）、Bianchi 2012（44 名；12 h 低估、4 h 高估）、Murayama 2014（143 篇／k=512／759 效应量／g=0.35 [0.32,0.38]／I²=63.0%）、Bäuml 2014（5 实验）、Abel 2019（4 实验）、Schönauer 2018（n=77）、O'Connor 2013（n=206）、Hancock 2019（63 篇／1094 效应量／r=0.40-0.21-0.17＋时间效应量未给）、Block & Zakay 1997（20 实验）——与 `data/p1_literature.csv` 逐条对齐。
- **口径**：`时间加速`（13 处）、`打断`（6 处）、`未来信息`（11 处）、`共情通道`（2 处）、`先验消失`（1 处）、`没有时间表示`（1 处）全部为否定式引用；`unverified_numbers.csv` 的 15 条 N/A 数字未写入。
- **决定**：表 4.2（S2）、表 8.2（S6）、表 8.3（S4）的示意值**保留**（datasrc 与紧邻句双标「示意（C），模型值不是读数」）——适用 `docs/CHAPTER-KIT.md` §3 同一条。
- **遗留**：附录悬空引用更新为 **A 4／D 14／E 9／F 16 处**；前置/后置未补。

## 2026-12-29　八轮：第一部分回稿验收通过（ch01–ch03）

- **回稿**：`source/ch01.html`（6,561 汉字／9 节／3 表）、`ch02.html`（6,412／9／3）、`ch03.html`（6,669／10／3）、`source/parts.json`（第一部分：desc 33 字、intro 361 字、summary 181 字；sections 与 h3 逐字一致）。
- **验收**：`lint` **error 0 / warn 0**（基线 1 error + 1 warn 归零）；`validate.sh` 通过（parts 1／chapters 3，禁词 0，五表 28/60/6/11/19）；只改了约定的四个文件。
- **体例核对（11 项元件，三章全齐）**：epi／route／box-takeaway 主提问／`class="lead"`（含年份＋句末等级）／编号节 9-10／`本章否证线（写死）`（1-A、1-B；2-A、2-B；3-A、3-B、3-C，带可执行判据）／三条判断句／box-summary 小结（5 条，含「它让出了什么」）／一句话带走／钩子（ch03 指向第 4 章锚点）／本章文献三栏（各 5 条）。行文件：define＋box-ledger＋借用边界各 1；无 `div.eq`（式子随文读）。
- **标注密度**：「（等级…）」35／41／47 次·章；溯源标签 22／25／31 次·章；禁词 0；仓内路径 0 处；别作名称 0 处；年份 9／6／12 处；反例字样 11／8／3 处。
- **硬事实核**：引用数字与 `data/p1_literature.csv` 对齐（Block & Zakay 20 实验；Murayama 143 篇／k=512／759 效应量／g=0.35 [0.32,0.38]；睡眠 n=44；既视感 n=206）；`先验消失`／`打断`／`没有时间表示` 各 1 处，全为否定式引用（定稿口径未退）。
- **决定**：表 2.2、表 3.3 的模型示意值**保留**（逐表 datasrc 与紧邻句都写「示意，模型值不是读数」）；已写进 `docs/CHAPTER-KIT.md` §3。
- **遗留**：正文悬空引用附录 A（4 处）、D（4 处）、E（3 处）、F（7 处）——附录最后补写时须与这些引用对得上；前置/后置未补。

## 2026-12-29　七轮：前置/后置也删除；体例二次对标（照《启封》）；第一部分提示词交付

**删除（作者决定：前置与后置也删，最后再补）**
- deleted source/front_preface.html — 派生自 docs/STRUCTURE.md／docs/THEORY.md／data/interface_map.csv — rebuild with 最后补全（前置/后置）
- deleted source/front_intro.html — 派生自 docs/STRUCTURE.md／docs/THEORY.md／data/interface_map.csv — rebuild with 最后补全（前置/后置）
- deleted source/front_howto.html — 派生自 docs/STRUCTURE.md／docs/THEORY.md／data/interface_map.csv — rebuild with 最后补全（前置/后置）
- deleted source/front_terms.html — 派生自 docs/STRUCTURE.md／docs/THEORY.md／data/interface_map.csv — rebuild with 最后补全（前置/后置）
- deleted source/front_roadmap.html — 派生自 docs/STRUCTURE.md／docs/THEORY.md／data/interface_map.csv — rebuild with 最后补全（前置/后置）
- deleted source/back_epilogue.html — 派生自 docs/STRUCTURE.md／docs/THEORY.md／data/interface_map.csv — rebuild with 最后补全（前置/后置）
- deleted source/back_postscript.html — 派生自 docs/STRUCTURE.md／docs/THEORY.md／data/interface_map.csv — rebuild with 最后补全（前置/后置）
- deleted source/back_glossary.html — 派生自 docs/STRUCTURE.md／docs/THEORY.md／data/interface_map.csv — rebuild with 最后补全（前置/后置）
- deleted source/back_series.html — 派生自 docs/STRUCTURE.md／docs/THEORY.md／data/interface_map.csv — rebuild with 最后补全（前置/后置）
- deleted source/back_references.html — 派生自 docs/STRUCTURE.md／docs/THEORY.md／data/interface_map.csv — rebuild with 最后补全（前置/后置）
- `build_config.py`：FRONT／BACK 置空（`[]`），保构建不报错。
- 现状：`source/` 只剩 `book.json`、`parts.json`（空 `[]`）。**lint 1 error（E00 找不到正文来源）＋1 warn（r17 反向力量句 0 处）**：写回第 1 章即消失；`validate.sh` 通过；产物重建。

**体例二次对标（实测三本）**
- 《启封》为最完整版：单节汉字中位 634（IQR 486–773）；每章表 3（1–7）；epi 1/章；route≈106 字；lead≈105 字（≤140）；钩子≈83 字；本章文献 5–6 条（三栏）；小结框 5 条 li；每章「（等级…）」≈24 次、溯源 ≈23 次；部分导语 335–490、小结 161–211 字；章题均 15–17 字、过半数带冒号。
- 《真空球》为早期体例：无 lead、无小结框、无等级标注（0 次/章），部分小结仅 42–62 字。
- `docs/CHAPTER-KIT.md` 增 **§0 实测对标表**，并把密度硬门改严（8–10 编号节、单节 ≥350 字、表 ≥2、等级标注 ≥8 次/章、溯源 ≥10 次/章、小结 ≥3 条、本章文献 ≥3 条）。
- `docs/STRUCTURE.md` 第一部分三章章题改纲领式：低熵的开放有限体：三个事实，一次碰撞／对称破缺与不对易：共享一份熵预算／结算与主观时间：长度与厚度是同一个积分。

**交付**：第一部分（ch01–ch03 整部分）提示词，供作者复制给受控会话。

## 2026-12-29　六轮：正文与附录清空；理论导出链与层次涌现补全；五轮文献；章写作要点

**删除（按作者决定「已写的正文全部删除，包括附录」；§9-3 留行）**
- deleted source/ch01.html — 派生自 docs/THEORY.md §1–§5、docs/SOURCE-EXTRACTION.md — rebuild with 任务卡重写（体例见 docs/CHAPTER-KIT.md）
- deleted source/ch02.html — 派生自 docs/THEORY.md §3–§4 — rebuild with 任务卡重写
- deleted source/ch03.html — 派生自 docs/THEORY.md §5–§8 — rebuild with 任务卡重写
- deleted source/appendix_a.html — 派生自 docs/THEORY.md §2／§12 — rebuild with 任务卡 03（A.6–A.10）
- deleted source/appendix_b.html — 派生自 data/README.md、docs/STRUCTURE.md — rebuild with 任务卡重写
- deleted source/appendix_c.html — 派生自 docs/PROTOCOL.md、docs/P1-VERIFICATION.md — rebuild with 任务卡 04（C.5 更正）
- deleted source/appendix_d.html — 派生自 docs/COVERAGE.md — rebuild with 任务卡重写
- deleted source/appendix_e.html — 派生自 data/interface_map.csv、docs/INTERFACE.md — rebuild with 任务卡重写
- deleted source/appendix_f.html — 派生自 docs/DATA-GAPS.md — rebuild with 任务卡重写
- `source/parts.json` 清空（`[]`）；`source/front_roadmap.html` 去掉已失效的「已写的三章」表与写法。

**理论（补「自然导出」与「层次的自然涌现」）**
- `docs/THEORY.md` 新增 **§13 自然导出链**（12 步：三事实→碰撞→三项→极值→对称破缺→不对易→结算→读出→三层→微观三层→η 梯度/相变→AI 缺基因层→RSI；每步给 输入/操作/输出、溯源标签 `[失配]`/`[耗散]`/`[容量]`/`[换序]`、等级、否证线）。
- 新增 **§14 层次涌现**：14.1 三层＝三项的承担者（Σ→基因层；KL→领域层；容量的选择→元层）；14.2 微观三层＝`x` 快慢弛豫分离＋`π` 的边界选择；14.3 梯度与相变＝`η` 这个比的两种情形；14.4 现象＝约束区（说不出站哪一项就退回展示）。
- `data/claims.csv` 加 **C25–C28**（三层承担者、微观三层、导出链、η 梯度非二元）；`docs/COVERAGE.md` 加 **#25–#28**。

**研究（五轮补 12 条 → 共 60 条）**
- 既视感（Aitken 2023 冲突账户；**反例** O'Connor 2013 n=206）、低调用窗口（Bäuml 2014 5 实验；**边界** Abel 2019 4 实验）、睡眠重组（Beijamini 2021 支持；**反例** Schönauer 2018 n=77）、语义背景（Neely & LeCompte 1999）、外化（Risko & Gilbert 2016）、文学判据（Hogan 2003；Koopman 2016 n=142；Menninghaus 2019）、外部节律锚（Springer 2025 方案）。
- 写入 `docs/P1-VERIFICATION.md` §7（含「必须写进第 5／第 7 章的反例与边界」）。

**写作装置**
- 新增 `docs/CHAPTER-BRIEFS.md`：28 章逐章的 必写机制／必写表／否证线草稿（`N-A`/`N-B`）／禁写，附「取料速查」表。

**校验**：lint 0 error / **warn 1**（r17 反向力量句 0 处——正文已删，写回即恢复）；validate 通过；产物已按现状重建（46 KB html / 19 KB md）。

## 2026-12-29　五轮：对齐三本纲领体例，章目表改为七部分 28 章

- **实测三本纲领**（`constraint-collapse` 35 章／`prior-entrenchment` 28 章／`memory-reconstruction` 28 章）：7 部分；每章 **6,120–10,221 汉字**、**8–17 节**、2–5 张表；章首 `epi` 题词＋`route` 路线＋`box-takeaway` 主提问；章末 `box-summary` 本章小结＋`box-takeaway` 一句话带走＋`钩子`＋`本章文献（典籍／外部研究／本书内部）`；每章有「本章否证线（写死）」与「三条判断句」两节；句末标等级、行文带溯源标签（《启封》最完整，28/28 项齐）。
- **`docs/CHAPTER-KIT.md` 重写**：照《启封》ch01 解剖的 11 项元件、行文件（define／box-ledger／nat 表＋datasrc／借用边界段）、等级与溯源标签（本作用文字标签 `[失配]`／`[耗散]`／`[容量]`／`[换序]`）、密度硬门（每章 ≥5,500 汉字、8–10 节、2–4 表）、禁则、部分的导语/小结写法。
- **`docs/STRUCTURE.md` 重写**：章目表改为 **七部分 28 章**（3/5/4/5/4/3/4）——一 起点（已写 3）／二 现象谱（5）／三 环境耦合（4）／四 谱系与相变（5）／五 文学艺术（4）／六 形式化与最小模型（3）／七 边界与收束（4）；章题改成纲领式短句（带冒号）；每章仍给约束区、主提问、反例/否证线、文献落点、模拟编号。
- **发现并记录**：已写的第一部分三章（1,785–1,976 汉字、6–7 节、缺题词/路线/小结框/三条判断句/本章文献/等级标注/溯源）**体例不合**，需按新 kit 重排扩写（待作者定）。
- **`source/front_roadmap.html`**：后续部分清单同步为七部分（不写数字，不写死计数）。

## 2026-12-29　四轮：完整章目表定稿（五部分 26 章）＋路线图同步

- `docs/STRUCTURE.md` 重写：§3 由「草名」改为**定稿章目表**——五部分 26 章（3/6/6/5/6，符合 5–7 部分 × 3–6 章、22–28 章）：一 总纲（已写 3）；二 现象谱（6）；三 谱系与相变（6）；四 文学艺术（5）；五 接口与边界（6）。每章给出：约束区（ℱ 的项/变量）、主提问、反例/否证线、文献落点（已核条目）、模拟（S 编号）。第二部分的第 9 章兼作部分合看；每部分导语/小结由该部首末章任务卡交付。
- `source/front_roadmap.html`：三处一行级同步（后续部分清单与章目表一致；「回忆」改为「越想越难与既视感」；「五座尚待形式化的桥」改为「五座桥的草稿（参数与尺度未定）」）；**不写数字**，不写死计数。
- `docs/HANDOVER.md` §5 优先队列更新：P1、五桥、S1–S8 已完成；剩余为「按章目表一部分一部分写正文」。
- 任务卡：03（附录 A 五桥 A.6–A.10）、04（附录 C 更正记录 C.5）已发，待受控回稿。

## 2026-12-29　三轮：五桥签认、S7/S8 补全、后记同步（正文未见新章）

- **五桥签认（作者点头）**：① 参数符号 `κ_T, κ_Σ, κ_C, σ₀, c₀`；② η 用比式 `η=g_rec/g_decay`（阈值 1）；⑤ `u = max_j P(背景类 j|e)`。记在 `docs/THEORY.md` §12。
- **模拟**：`analysis/sim_settlement.py` 再加 **S7**（η 梯度形状：期望层数 1/(1−η)，可达 k 阶 η^(k−1)；η=1 为阈值）与 **S8**（Landau 分岔：r=κ_T T−κ_Σ βσ₀(M−1)−κ_C λc₀(M−1)，阈值 r=0，本例 β_c≈0.200；v≠0 一阶与滞回）；`analysis/README.md`、`docs/NUMBERS.md` §2、`docs/DATA-NEEDS.md` §2 同步。
- **正文同步（一句）**：`source/back_postscript.html` 后记的把「五座桥还要形式化／P1 只做到摘要级」改成「草稿已写出、参数与尺度未定／P1 核过一轮、闭源仍摘要级、三条经典只核到题录」。
- **任务卡**：已按 HANDOVER §4.1 发出「附录 A 五桥形式化」（A.6–A.10＋表 A.2），待受控会话回稿后验收。

## 2026-12-29　二轮：追加素材、全文补查、模拟补全、动物梯队文献化、五桥草稿（正文未动）

- **追加素材**（`C:\Users\16103\Downloads\追加素材.txt`）提取进 `docs/SOURCE-EXTRACTION.md` §10（睡眠无锚点→读数不生成；梦情绪 δ 尖峰；小说首读同构）；三条新主张入 `data/claims.csv`（C22–C24）与 `docs/COVERAGE.md`（#22–#24）。
- **查新**：新入 9 条文献（`data/p1_literature.csv` 追加至 48 行）：Fosse 2001（9 人/88 报告/74% 含情绪）、van der Helm 2011、Gujar 2011、Perogamvros 2013、Horton 2015、Bianchi 2012（44 人；无时间线索时 12 h 低估、4 h 高估）、Phan 2003、Németh 2022、Schoeller 2016。查新结论：**(A) 现象不新、措辞新；(B) 「δ 尖峰＋小说首读同构」无现成表述 → 概念整合（C）**。写入 `docs/P1-VERIFICATION.md` §5。
- **全文补查**：Unpaywall/Semantic Scholar/Wikipedia 试过；18 条闭源确认无可取 OA（见 §4 仍缺）；三条经典题旨经百科级二手核实，**数值仍 N/A**。
- **模拟**：`analysis/sim_settlement.py` 从 S1–S3 扩到 **S1–S6**（S3 三时相；S4 梦/清醒节点密度比；S5 可归类度阈值 u_c=0.40；S6 δ 尖峰）；`analysis/README.md`、`docs/NUMBERS.md` §2、`docs/DATA-NEEDS.md` §2 同步。
- **动物梯队文献化**：`data/animal_meta_ladder.csv` 加 3 列（evidence / evidence_note / evidence_grade），12 条文献锚点；`docs/P1-VERIFICATION.md` §6。**仍缺**：蚂蚁/狮子/猪无元认知实验；η 无定义（五桥②）。
- **五桥草稿**：`docs/THEORY.md` §12（① Landau 分岔 r=0；② η=g_rec/g_decay 阈值 1；③ b 弛豫/滞回；④ 离线弛豫/稀疏读出与 δ 尖峰；⑤ 可归类度 c(u)=(1−u)c_max，u_c=1−θ/c_max）；附「签认清单」三处待作者点头；**未进附录 A**。
- **源/附录同步（一行级）**：`source/appendix_b.html`（表 B.1 的 animal_meta_ladder 行字段与状态、B.3 六个模型句）。

## 2026-12-29　P1 文献第一轮核验（数据与账；正文未动）

- `data/p1_literature.csv`：扩为 9 列（新增 `n`、`effect`）；39 条逐条核回：题录（题名/作者/年份/卷期页）按 DOI 解析（OpenAlex、Europe PMC、arXiv API），摘要取出版社摘要/Europe PMC，OA 条目另取全文片段补样本量。
- 可引数值新增：RIF 元分析 g=0.35 [0.32,0.38]（143 篇、k=512、759 效应量、I²=63%）；flow 元分析 63 篇/1094 效应量（r=0.40/0.21/0.17）；白噪 2014（25/29/36）、白噪 2022（40/39）；清醒梦 2014（5/8/8）、2018（7 名/6 名达成清醒）；社媒戒断 2018（294+121=415）；LLM 时间估计（68 任务/4 模型族/4–7×，p<0.001）；AIDE²（8 天/7 次/4 基准）。
- 更正 4 条（原写法—现写法—触发证据）：`Walker 2005` → **`Stickgold 2005`**；`Seth 2018` → `Seth & Tsakiris 2018`《Being a Beast Machine》；6 条标签式条目改为“作者+年”；Erlacher 2014 补注在线日期 2013-12-31。
- 文档：`docs/P1-VERIFICATION.md` 重写（39 条逐条表、三档状态表、更正记录、下一轮待办）；`docs/DATA-GAPS.md` §2、`docs/DATA-NEEDS.md` §1、`data/README.md`、`docs/STRUCTURE.md` 同步。
- 正文同步（仅一行级事实，未写新正文）：`source/appendix_b.html` 表 B.1 的 P1 行字段与状态；`source/appendix_f.html` F.2 的 P1 缺口句。
- 新增 `data/unverified_numbers.csv`（U01–U16）：原素材 §5 里 16 个无题录落点的数字分开登记：1 条已核、1 条部分核、1 条不可核（L5）、1 条作废、12 条 N/A。
- 源/附录同步：`source/appendix_b.html` 表 B.1（P1 行字段/状态、修正 interface_map 字段名、新增 unverified_numbers 行）；`source/appendix_c.html` 表 C.1 的 B 行；`source/appendix_f.html` F.2；`source/back_references.html` 二标题。
- 脚本：`scripts/validate.sh` 把 `unverified_numbers.csv` 纳入数据表校验。
- 未做：闭源 18 条全文；3 条经典摘要；梦节点密度比；白噪“深度沉浸”对照；短视频三时相；LLM/RSI 跨模型复现；等级未上调到 A。

## 2026-12-29　研究纲领立项（在写，C 级，未发布）

- 新建本仓 `settlement-time`（《结算：主观时间的长度与厚度——低熵开放有限体的变分纲领》）。
- 建装置：`build_config.py`、`build_book.py`、`build_epub.py`、`build_markdown.py`；`source/`、`docs/`、`data/`、`analysis/`、`assets/`、`scripts/`、`versions/`、`README.md`、`CITATION.cff`、`校对清单.md`。
- 正文：第一部分三章（低熵开放有限体／对称破缺与不对易／结算与主观时间）；前置 5 件、后置 5 件、附录 A—F。
- 文档：THEORY（理论图景 v0）、SOURCE-EXTRACTION（原素材 40 问 40 答提取）、P1-VERIFICATION（摘要级核验）、INTERFACE、STRUCTURE、COVERAGE、DATA-GAPS、DATA-NEEDS、PROTOCOL、RELEASE-NOTES、OPEN-CONTRIBUTION。
- 数据：claims.csv、p1_literature.csv、animal_meta_ladder.csv、interface_map.csv。
- 分析：sim_settlement.py（S1–S3 最小示意模拟，C）。
- 未做：后续部分正文；五座形式化桥；P1 全文核验；发布/DOI/registry/合集。
