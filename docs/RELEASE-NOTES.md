# 发布说明（初稿）

## 2026-12-29　研究纲领立项（C 级，未发布）

- 新建本仓：`settlement-time`（《结算：主观时间的长度与厚度——低熵开放有限体的变分纲领》）。
- 体例参考《真空球》：建 `build_config.py`/三个薄壳、`source/`、`docs/`、`data/`、`analysis/`、`assets/`、`scripts/`、`versions/`。
- 正文：写第一部分三章（第 1 章 低熵开放有限体；第 2 章 对称破缺与不对易；第 3 章 结算与主观时间）。
- 装置：前置 5 件、后置 5 件、附录 A–F、术语表、参考文献、series 页。
- 文档：THEORY（理论图景 v0）、SOURCE-EXTRACTION（原素材提取）、P1-VERIFICATION（核验表，后于 2026-12-29 第一轮重写）、INTERFACE、STRUCTURE、COVERAGE、DATA-GAPS、DATA-NEEDS、PROTOCOL。
- 数据：claims.csv、p1_literature.csv、animal_meta_ladder.csv、interface_map.csv。
- 分析：analysis/README.md 与 sim_settlement.py（最小示意模拟，C）。
- 状态：C 级在写；尚未进入十本计数、registry 与合集；未发布；无 DOI。
- 边界：物理时间本体悬置；五座形式化桥待补；P1 已完成第一轮（题录 39/39、摘要与 OA 全文片段、4 条更正）；闭源 18 条仍摘要级；不做人类实验。

## 2026-12-29　增补：P1 文献第一轮核验（数据与账；正文未动）

- `data/p1_literature.csv` 扩为 9 列（+`n`、`effect`）；39 条逐条核回；4 条更正（含 `Walker 2005` → `Stickgold 2005`）。
- 详见 `docs/P1-VERIFICATION.md` §0–§4 与 `versions/CHANGELOG.md`。

## 2026-12-29　Zenodo 首版发布

- 记录 **25764093**；版本 DOI **10.5281/zenodo.25764093**；概念 DOI **10.5281/zenodo.25764092**。
- 交付：印刷版 PDF 416 页 A4、电阅版 618 页 B5、EPUB 3、HTML（两版）、Markdown（单文件＋分章 zip）、封面 SVG、工作台（单文件）、README、RELEASE-NOTES、MANIFEST、SHA256SUMS、CITATION.cff。
- 本版订正（2026-12-30 收尾）：封面满版（补 `extra.css` 与 B5 封面规则，整册不再被缩 0.93）；目录跳转（前置小节 id 撞章改名）；内容提要 173→879 汉字；封面重绘（不对易小方 Δ 与锚点密度刻度线 `a=dN/dt`）。
