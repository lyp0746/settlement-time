#!/usr/bin/env bash
# 组装可发布交付包（仅读者可见内容）。BASE 可覆盖。
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
[ -f .env.build ] && . ./.env.build
PY="${PYTHON:-${PY:-python}}"
BASE="${BASE:-settlement-time}"

echo "== 构建最新产物 =="
bash scripts/build.sh >/dev/null

REL="$ROOT/release"
rm -rf "$REL"; mkdir -p "$REL"
copy() { if [ -f "$1" ]; then cp "$1" "$2"; echo "  + $(basename "$2")"; fi; }

copy output/book.pdf          "$REL/$BASE-print.pdf"
copy output/book-ereader.pdf  "$REL/$BASE-ereader.pdf"
copy output/book.epub         "$REL/$BASE.epub"
copy output/book.html         "$REL/$BASE.html"
copy output/book-ereader.html "$REL/$BASE-ereader.html"
copy output/markdown/book.md  "$REL/$BASE.md"
copy assets/svg/cover.svg     "$REL/$BASE-cover.svg"

if [ -d output/markdown ]; then
  mkdir -p "$REL/$BASE-markdown"; cp -r output/markdown/. "$REL/$BASE-markdown/"
  "$PY" - "release/$BASE-markdown.zip" "output/markdown" <<'PY'
import os, sys, zipfile
out, src = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(src):
        for f in files:
            p = os.path.join(root, f); z.write(p, os.path.relpath(p, src))
PY
  echo "  + $BASE-markdown.zip"
fi
copy README.md              "$REL/README.md"
copy docs/RELEASE-NOTES.md   "$REL/RELEASE-NOTES.md"

cat > "$REL/MANIFEST.txt" <<'EOF'
settlement-time — 发布包清单
=======================
settlement-time-print.pdf    印刷版 PDF
settlement-time-ereader.pdf  电子阅读版 PDF
settlement-time.epub         EPUB 3
settlement-time.html         网页版
settlement-time-ereader.html 网页版（电子阅读版式）
settlement-time.md           合并 Markdown
settlement-time-markdown/    分文件 Markdown
settlement-time-markdown.zip 分文件 Markdown（zip）
settlement-time-cover.svg    封面矢量
README.md               引用与说明
RELEASE-NOTES.md        本版修订说明
SHA256SUMS              逐文件 SHA256
数据缺口与边界见正文附录 F 与 docs/DATA-GAPS.md。
明确不包含：analysis/ 脚本、data/ 原始数据、source/ 源文件、*.py、CHANGELOG、校对清单。
EOF

REL_PY="$REL"
if command -v wslpath >/dev/null 2>&1; then REL_PY="$(wslpath -w "$REL")"; fi
"$PY" - "$REL_PY" <<'PY'
import os, sys
rel = sys.argv[1]
mf = os.path.join(rel, "MANIFEST.txt")
text = open(mf, encoding="utf-8").read()
missing = [f for f in sorted(os.listdir(rel)) if f not in ("MANIFEST.txt", "SHA256SUMS") and f not in text]
if missing:
    with open(mf, "a", encoding="utf-8") as f:
        f.write("\n（自动补充：以下文件亦在本包内）\n")
        for m in missing:
            f.write("%-30s %s\n" % (m, "见文件本身"))
PY

"$PY" - "$REL_PY" <<'PY'
import hashlib, os, sys
rel = sys.argv[1]
lines = []
for root, _, files in os.walk(rel):
    for f in sorted(files):
        if f == "SHA256SUMS": continue
        p = os.path.join(root, f)
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        lines.append("%s  %s" % (h, os.path.relpath(p, rel).replace("\\", "/")))
lines.sort(key=lambda s: s.split("  ", 1)[1])
open(os.path.join(rel, "SHA256SUMS"), "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
print("SHA256SUMS:", len(lines), "files")
PY

BAD=$(find "$REL" -maxdepth 1 -type f \( -name '*.py' -o -name '*.json' -o -name '*.xlsx' -o -name '*.csv' -o -name 'CHANGELOG.md' -o -name '校对清单*' \) || true)
[ -n "$BAD" ] && { echo "ERROR: 发布包含非发布内容："; echo "$BAD"; exit 1; }
echo "== release/ 已生成 =="; ls -lh "$REL"
