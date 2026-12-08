"""把模块化单页工作台打包成完全离线的 index.html。

用法：python scripts/bundle.py
输入：index.modular.html、data/graph-data.js、data/workflow-data.js、vendor/d3.v7.9.0.min.js
输出：../国际主义风格知识系统.html（仓库根目录主页面，D3 与数据全部内联，单独一个文件即可在任何预览方式下打开）
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "index.modular.html"
OUTPUT = ROOT.parent / "国际主义风格知识系统.html"
ASSETS = [
    "vendor/d3.v7.9.0.min.js",
    "data/graph-data.js",
    "data/workflow-data.js",
]

html = SOURCE.read_text(encoding="utf-8")
for rel in ASSETS:
    tag = f'<script src="{rel}"></script>'
    if tag not in html:
        raise SystemExit(f"未找到脚本引用：{tag}")
    code = (ROOT / rel).read_text(encoding="utf-8")
    lowered = code.lower()
    if "</script" in lowered or "<!--" in code or "-->" in code:
        raise SystemExit(f"脚本内容不适合内联：{rel}")
    html = html.replace(
        tag,
        f'<script data-bundled="{rel}">\n{code}\n</script>',
        1,
    )

OUTPUT.write_text(html, encoding="utf-8")
print(f"已生成 {OUTPUT} ({OUTPUT.stat().st_size} bytes)")
