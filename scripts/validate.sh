#!/usr/bin/env bash
# 质量门禁：结构、数据、禁用词、EPUB 结构（若已构建）
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
export PYTHONIOENCODING=utf-8
[ -f .env.build ] && . ./.env.build
PY="${PYTHON:-${PY:-python}}"

echo "== 源文件与 JSON 校验 =="
"$PY" - <<'PY'
import json, os, glob, re, sys
book=json.load(open('source/book.json',encoding='utf-8'))
parts=json.load(open('source/parts.json',encoding='utf-8'))
chs=sorted(os.path.basename(p) for p in glob.glob('source/ch*.html'))
print('book:',book.get('title'),'|',book.get('date'))
print('parts:',len(parts),'| chapters:',len(chs))
for p in parts:
    for c in p.get('chapters',[]):
        if c.get('written') and not os.path.exists(os.path.join('source',c['file'])):
            print('缺文件:',c['file']); sys.exit(1)
BAN=['必然失败','必然崩溃','注定失败','注定崩溃','不可避免','无法消除','死路','无可挽回']
bad=[]
for p in glob.glob('source/*.html'):
    t=open(p,encoding='utf-8').read()
    for w in BAN:
        if w in t: bad.append((os.path.basename(p),w))
if bad: print('禁词:',bad); sys.exit(1)
print('禁词: 0')
PY

echo "== 数据表校验 =="
"$PY" - <<'PY'
import csv, os
for f in ['claims.csv','p1_literature.csv','animal_meta_ladder.csv','interface_map.csv','unverified_numbers.csv']:
    p=os.path.join('data',f)
    rows=list(csv.reader(open(p,encoding='utf-8')))
    print(f, 'header', len(rows[0]), 'rows', len(rows)-1)
PY

echo "== EPUB 结构校验（若已构建）=="
"$PY" - <<'PY'
import sys, zipfile, os
from lxml import etree
p='output/book.epub'
if not os.path.exists(p):
    print('未找到 output/book.epub，跳过（先运行 scripts/build.sh）'); sys.exit(0)
z=zipfile.ZipFile(p)
assert z.read('mimetype')==b'application/epub+zip', 'mimetype 错误'
bad=[]
for n in z.namelist():
    if n.endswith(('.xhtml','.opf','.ncx','.xml')):
        try: etree.fromstring(z.read(n))
        except Exception as e: bad.append((n,str(e)))
print('XML 解析错误：', bad or '无')
print('条目数：', len(z.namelist()))
PY

echo "== 分析脚本可运行 =="
if ! "$PY" analysis/sim_settlement.py >/dev/null; then echo "sim_settlement.py FAIL"; exit 1; fi
echo "sim_settlement.py OK"

echo "校验完成。"
