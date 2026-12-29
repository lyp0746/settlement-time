# -*- coding: utf-8 -*-
"""结算（settlement-time）的构建配置（引擎见 _series/tools/bookkit/book.py）。"""

ROOT_NAME = 'settlement-time'

FRONT = [
    ('总纲　结算：主观时间的长度与厚度', 'front_preface.html', 'preface'),
    ('导论　这本书在做什么、不做什么', 'front_intro.html', 'intro'),
    ('怎么读：四种读者，四条路线', 'front_howto.html', 'howto'),
    ('术语与符号', 'front_terms.html', 'terms'),
    ('路线图', 'front_roadmap.html', 'roadmap'),
]

BACK = [
    ('结语　把这本书交出去之后', 'back_epilogue.html', 'apxe'),
    ('后记　写这本书的人', 'back_postscript.html', 'apxp'),
    ('术语表', 'back_glossary.html', 'apxg'),
    ('本系列', 'back_series.html', 'apxs'),
    ('参考文献与延伸阅读', 'back_references.html', 'apxr'),
    ('附录 A　形式化与证明', 'appendix_a.html', 'apxA'),
    ('附录 B　数据与复现', 'appendix_b.html', 'apxB'),
    ('附录 C　协议与稳健性', 'appendix_c.html', 'apxC'),
    ('附录 D　可证伪登记簿', 'appendix_d.html', 'apxD'),
    ('附录 E　工具与清单', 'appendix_e.html', 'apxE'),
    ('附录 F　证据与数据缺口', 'appendix_f.html', 'apxF'),
]

MERGE_PARAGRAPHS = False
FORMULA_LAB = False
FLOW_TABLES = False
PART_ART = False
EXTRA_TERMS = False

merge_paragraphs = MERGE_PARAGRAPHS
formula_lab = FORMULA_LAB
flow_tables = FLOW_TABLES
part_art = PART_ART
extra_terms = EXTRA_TERMS
front = FRONT
back = BACK
