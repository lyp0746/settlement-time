# data/ 数据说明

| 文件 | 内容 | 字段 |
|---|---|---|
| `claims.csv`（28 行） | 主张—推导状态—落点—否证线—等级 | id, claim, level, locus, prediction, falsifier, grade |
| `p1_literature.csv`（60 行） | P1 文献核验（题录＋摘要＋可取的全文片段） | group, citation, year, doi, n, effect, data_or_conclusion, grade, use |
| `animal_meta_ladder.csv` | 弱元层梯度（口述梯队，C） | level, taxon, note, grade |
| `interface_map.csv` | 与系列作品的接口 | own_term, interface_to, interface_term, boundary_note |
| `unverified_numbers.csv` | 原素材中出现、尚无文献落点的数字（登记为 N/A，不引用） | id, group, value, source, status, note |

说明：
- 这些表是**登记与核验**，不是新测量；等级按 `docs/PROTOCOL.md` 与 `docs/COVERAGE.md`。
- `p1_literature.csv` 于 2026-12-29 第一轮逐条核回（39/39）：题录按 DOI 解析，摘要取出版社摘要/Europe PMC，OA 条目另取全文片段补样本量。扩列：`n`（样本量/条数）、`effect`（效应量或方向）；核不到的写 `N/A`，不记 0。
- 仍有三条经典（1973/1974/1982）只核到题录（摘要 N/A，题旨经百科级二手核实）；18 条闭源仅摘要（Unpaywall/S2/Crossref/Wikipedia 均试过）；等级未上调至 A。详见 `docs/P1-VERIFICATION.md` §2、§3、§5、§6。
- `animal_meta_ladder.csv` 的口述梯队来自 2026-12-29 的作者口径（C），待文献化。
- `unverified_numbers.csv`：19 条。1 条已核（U06）、1 条部分核（U04）、1 条不可核（U15，L5）、1 条作废（U16，与定稿口径冲突）；其余 15 条均记 N/A（含 U17–U19 追加素材的三条），不得写入正文数字。
- 增行不改旧行；改错另开更正行并注明触发证据。
