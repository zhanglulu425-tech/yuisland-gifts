"""Generate a transparent optional blind-play edition from the canonical single-file game.
No game execution. The story JSON is data only; the generated engine stays readable.
"""
import argparse
import ast
import io
import json
from pathlib import Path
import zipfile

BASE = Path(__file__).resolve().parent / "blindbox"
SOURCE = BASE / "christmas_blindbox.py"
DATA = "christmas_stories.json"
ENGINE = "blindbox_play.py"
BUNDLE = "blindbox-play.zip"
FIELDS = ("SENDER", "RECIPIENT", "CARD", "GIFTS", "EXTRA", "REDRAW_LINES", "REDRAW_BLESSING")


def render():
    source = SOURCE.read_text(encoding="utf-8")
    tree = ast.parse(source)
    values = {}
    replacements = []
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            key = node.targets[0].id
            if key in FIELDS:
                values[key] = ast.literal_eval(node.value)
                replacements.append((node.lineno - 1, node.end_lineno, f'{key} = _STORIES["{key}"]\n'))
    if set(values) != set(FIELDS):
        raise ValueError("Canonical story structure changed")
    lines = source.splitlines(keepends=True)
    for start, end, replacement in sorted(replacements, reverse=True):
        lines[start:end] = [replacement]
    body = "".join(lines)
    doc = ast.get_docstring(tree, clean=False)
    assert doc and body.count('"""'+doc+'"""') == 1
    description = """聖誕盲盒 · 明文盲玩版
由原單檔生成，玩法與 G4/G3 郵票格式一致。
只用 Python 3 標準庫，無網路、不寫檔；僅讀同目錄 christmas_stories.json。
JSON 是純文字資料，用 json.loads 解析，不執行資料中的內容。
想避免劇透，可先審閱這份明文邏輯；資料也完全公開，可自行驗證。
python3 blindbox_play.py draw
python3 blindbox_play.py "resume <郵票>; play 1"
python3 blindbox_play.py "draw; envelope"
其他指令見 help。原單檔 christmas_blindbox.py 照常可用。
"""
    body = body.replace('"""'+doc+'"""', '"""'+description+'"""', 1)
    old = "import re,secrets,sys,hashlib\n"
    new = '''import re,secrets,sys,hashlib,json
from pathlib import Path
# Read exactly one sibling data file, never execute it or read caller-supplied paths.
try:
    _STORIES = json.loads(Path(__file__).with_name("christmas_stories.json").read_text(encoding="utf-8"))
except (OSError, ValueError) as err:
    raise SystemExit("找不到或無法解析同目錄 christmas_stories.json；請一起取得盲玩版兩個檔案。") from err
'''
    assert body.count(old) == 1
    body = body.replace(old, new, 1)
    files = {
        ENGINE: body.encode("utf-8"),
        DATA: (json.dumps(values, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
    }
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name, data in sorted(files.items()):
            info = zipfile.ZipInfo(name, (2026, 12, 25, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, data, compresslevel=9)
    files[BUNDLE] = stream.getvalue()
    return files


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for name, data in render().items():
        path = BASE / name
        if args.check:
            if path.read_bytes() != data:
                raise ValueError("Outdated file: " + name)
        else:
            path.write_bytes(data)
    print("OK: readable blind-play engine, inert JSON and deterministic ZIP")
