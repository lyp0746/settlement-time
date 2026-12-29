# 结算 · Settlement

**主观时间的长度与厚度——低熵开放有限体的变分纲领**

*The Length and Thickness of Subjective Time: A Variational Program for Low-Entropy Open Finite Systems*

> **仓库名**：`settlement-time`
> **系列**：研究纲领（系列之外的新纲领；**尚未进入系列作品计数、registry 与合集**）
> **版本**：2026-12-29 立项与首版完稿／2026-12-30 收尾（支撑章增厚、附录、前置后置）
> **状态**：C 级完稿；**已发布**（2026-12-29 首版）
> **本版 DOI**：[10.5281/zenodo.25764093](https://doi.org/10.5281/zenodo.25764093)　·　**概念 DOI**：[10.5281/zenodo.25764092](https://doi.org/10.5281/zenodo.25764092)
> **规模**：7 部分 28 章 ＋ 附录 A–F ＋ 前置 5 件、后置 5 件；正文 189,972 汉字，全书 source 合计 212,920 汉字（实测，见 `scripts/validate.sh` 与 `source/`）
> **许可**：正文与图 CC BY 4.0　·　代码（`analysis/`、`scripts/`）MIT

---

## 中文

一本只给方向与边界的**研究纲领**：从一个低熵的开放有限体出发，用一条变分骨架自然导出对称性破缺、不对易、结算与主观时间，并把锚点密度、三层结构、动物弱元层梯度与人类相变、AI 缺基因层、短视频两时相、白噪音阻断深度沉浸、梦的节点密度、文学艺术分区展示全部挂回同一条生成链。

**核心一句话**：一个低熵开放有限体与高熵环境的碰撞逼出边界与选择；边界选择与内部编码共享同一份有限熵预算，因而一般不对易；不对易的次序差不能被抹平，只能串行结算；**主观时间就是这场结算的读出，长度与厚度在此统一。**

**七部分**：一 起点（低熵开放有限体／对称破缺与不对易／结算与主观时间）；二 现象谱（锚点／思考与学习／睡眠与书写／越想越难与既视感／梦）；三 环境耦合（短视频两时相／白噪音／歌词与对话／恢复）；四 谱系与相变（弱元层梯度／动物的时间／人类相变／AI 的两层与缺的那一层／递归自我改进）；五 文学艺术（判据与共识／五类作品分区／首次完整意识到／展示层的边界）；六 形式化与最小模型（骨架的极限／五座桥／最小模型能算什么）；七 边界与收束（反例清单／本书不主张什么／同名不同物／停止规则与接手）。

**纪律**：物理时间本体悬置；信息熵为主变量，热力学熵与信息熵分开写；模型值不是读数；N/A 不记 0；结论强度不超过证据强度；每一条都留否证线；不做人类实验，P1 既有研究优先，不够才做 P2 最小模拟。

**它不做什么**：不做统一理论、不做预测、不做处方；不把文学展示当数学推导；不把预印本当 A/B；不进入十本计数与合集（目前）。

## English

A grade-C research program: starting from a low-entropy open finite system, a variational skeleton derives symmetry breaking, non-commutativity, settlement, and subjective time; anchor density unifies the length and thickness of lived time. Physical time is bracketed; information entropy (not thermodynamic entropy) is the main variable; model values are not readings; every claim carries a falsification line.

## 结构与装置

| 装置 | 位置 |
|---|---|
| 理论主稿 | `docs/THEORY.md`（§12 五桥草稿、§13 自然导出链、§14 层次涌现） |
| 原素材提取 | `docs/SOURCE-EXTRACTION.md`（含 §10 追加素材） |
| 素材覆盖审计 | `docs/SOURCE-COVERAGE.md`（G1–G14 分流与每部分支撑章） |
| P1 文献核验 | `docs/P1-VERIFICATION.md`、`data/p1_literature.csv`（60 条） |
| 接口表 | `docs/INTERFACE.md`、`data/interface_map.csv`、附录 E |
| 结构 / 章目 | `docs/STRUCTURE.md`（七部分 28 章；每部分支撑章 hub） |
| 章写作契约 / 章要点 | `docs/CHAPTER-KIT.md`、`docs/CHAPTER-BRIEFS.md` |
| 覆盖（主张—等级—否证线） | `docs/COVERAGE.md`（28 行） |
| 缺口／需求／协议 | `docs/DATA-GAPS.md`、`docs/DATA-NEEDS.md`、`docs/PROTOCOL.md` |
| 正文 | `source/`（front 5 / ch01–ch28 / back 5 / appendix A–F） |
| 数据 | `data/`（claims 28、p1_literature 60、unverified_numbers 19、animal_meta_ladder 6、interface_map 11） |
| 分析 | `analysis/sim_settlement.py`（S1–S8，C 级示意） |
| 构建 | `build_config.py` + `build_book.py` / `build_epub.py` / `build_markdown.py`（薄壳，引擎在 `_series/tools/bookkit`） |
| 校验 | `scripts/validate.sh`、`scripts/build.sh`、`scripts/release.sh` |

## 构建与校验

```bash
PY="/mnt/d/0_Code/Iris Series/.venv/Scripts/python.exe"
"$PY" analysis/sim_settlement.py    # 最小示意模拟（C）
bash scripts/validate.sh            # 结构/数据/禁词/模拟校验
bash scripts/build.sh               # PDF/EPUB/Markdown
```

校阅：在工作区根运行 `python _series/lint/lint.py --item settlement-time`（应为 error 0 / warn 0）。

## 边界与否证

见 `source/appendix_d.html`（五条否证线 F1–F5 与全书否证线索引）与 `docs/COVERAGE.md`。**本卷没有一条否证线被实际读数触发过**；全部「待检验」。

## 发布状态

**已发布（2026-12-29 首版）**：版本 DOI `10.5281/zenodo.25764093`，概念 DOI `10.5281/zenodo.25764092`（Zenodo 记录 25764093）。
尚未进入系列作品计数（`works`）与合集；`registry.json` 只在 `unpublished` 留一行。`.zenodo.json`／`CITATION.cff` 已回填 DOI。下载见 GitHub Release（资产名 ASCII）。
