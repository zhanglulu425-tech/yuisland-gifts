"""Optional local check of published text/bytes. Does not run gift code or use a network."""
import ast
import hashlib
import json
import re
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(name):
    return (ROOT / name).read_bytes().decode("utf-8")


def check(ok, where):
    if not ok:
        raise ValueError("Mismatch in " + where)


def ticket_sources(html):
    # Keep every tag and line. Omit only the base64 payloads in the reading copy.
    view = re.sub(r"(data:(?:image/webp|font/ttf);base64,)[A-Za-z0-9+/=]+",
                  r"\1[omitted]", html)
    scripts = re.findall(r'<script nonce="draft">\n(.*?)</script>', html, re.S)
    check(len(scripts) == 1, "ticket script count")
    return view, scripts[0]


def verify():
    targets = set()
    for line in read("SHA256SUMS").splitlines():
        digest, name = line.split("  ", 1)
        path = (ROOT / name).resolve()
        check(path.is_relative_to(ROOT) and not Path(name).is_absolute(), "manifest path")
        check(name not in targets and hashlib.sha256(path.read_bytes()).hexdigest() == digest, name)
        targets.add(name)
    print(f"{len(targets)} files match SHA256SUMS")

    shop = read("index.html")
    for gift in ("note", "blindbox", "time-ticket", "liuyao"):
        card = read(gift + "/card.txt").strip()
        check(card and card in shop and read(gift + "/guide.txt").startswith(card), gift)
        send = read(gift + "/send.html")
        check(card in send and send.count("<section id=") == 1
              and f'<section id="{gift}"' in send and "<nav " not in send, gift + " single page")
        check(f'href="./{gift}/send.html"' in shop, gift + " single link")

        if gift != "blindbox":
            for answer in read(gift + "/replies.txt").splitlines():
                check(answer.partition("｜")[2] in shop, gift + " reply")
    # Primary invitation must precede both alternatives; plain text remains playable.
    for content in (read("README.md"), read("blindbox/README.md"), shop, read("blindbox/send.html")):
        order = [content.index(label) for label in ("Python 完整遊玩版", "Web 版", "純文字簡略版")]
        check(order == sorted(order), "blindbox invitation order")
        check("python3 blindbox_play.py draw" in content, "draw command")
    view, script = ticket_sources(read("time-ticket/index.html"))
    check(view == read("time-ticket/source.txt"), "ticket text")
    check(script == read("time-ticket/script.txt"), "ticket JavaScript")

    tree = ast.parse(read("blindbox/christmas_blindbox.py"))
    toys = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
                and getattr(n.targets[0], "id", None) == "GIFTS")
    web = json.JSONDecoder().raw_decode(read("blindbox/index.html").split("const GIFTS=", 1)[1])[0]
    check(toys == web and len(toys) == 5, "web and Python stories")
    for index, toy in enumerate(toys):
        guide = read("blindbox/guide.txt")
        for _, label, scene in toy["actions"]:
            check(label in guide and scene in guide, "story guide")
            if index < 4:
                item = read(f"blindbox/{index + 1}.txt")
                check(all(s in item and s in shop for s in (toy["opening"], label, scene)), "box text")
            else:
                check(scene not in shop and toy["name"] not in shop, "hidden story")
    render = runpy.run_path(str(ROOT / "build_blindbox.py"))["render"]
    for name, data in render().items():
        check((ROOT / "blindbox" / name).read_bytes() == data, "blind-play generation " + name)
    blind = read("blindbox/blindbox_play.py")
    data = json.loads(read("blindbox/christmas_stories.json"))
    check(data["GIFTS"] == toys and all(toy["name"] not in blind for toy in toys),
          "story data isolation")
    for name in ("blindbox_play.py", "christmas_stories.json", "blindbox-play.zip"):
        digest = hashlib.sha256((ROOT / "blindbox" / name).read_bytes()).hexdigest()
        check(digest in shop and digest in read("blindbox/send.html"), name + " published digest")
    # The compact machine-readable manifest describes only the published game files.
    manifest = json.loads(read("blindbox/manifest.json"))
    rev = manifest["source_commit"]
    check(manifest["format"] == "yuisland-blindbox-v1" and re.fullmatch(r"[0-9a-f]{40}", rev), "manifest version")
    expected = {
        "blindbox_play.py": "engine",
        "christmas_stories.json": "story_data",
        "blindbox-play.zip": "bundle",
        "christmas_blindbox.py": "optional_single_file",
    }
    check(len(manifest["files"]) == len(expected), "manifest entries")
    for item in manifest["files"]:
        name = item["filename"]
        check(expected.pop(name, None) == item["role"], "manifest filename and role")
        payload = (ROOT / "blindbox" / name).read_bytes()
        check(item["bytes"] == len(payload) and item["sha256"] == hashlib.sha256(payload).hexdigest(),
              "manifest digest " + name)
        expected_url = f"https://raw.githubusercontent.com/zhanglulu425-tech/yuisland-gifts/{rev}/blindbox/{name}"
        check(item["url"] == expected_url, "immutable file URL " + name)
        if name != "blindbox-play.zip":
            for page in (shop, read("blindbox/send.html"), read("blindbox/README.md")):
                check(expected_url in page, "fixed Python asset link " + name)
    check(not expected and "blindbox/manifest.json" in targets, "manifest coverage")
    for page in (read("README.md"), read("blindbox/README.md"), shop, read("blindbox/send.html")):
        check("manifest.json" in page and "/main/blindbox/" not in page, "manifest discoverability")
    print("OK: 4 cards, 4 independent send pages, 5 boxes, 15 actions, ticket source + script, blind-play generation, pinned manifest")


if __name__ == "__main__":
    verify()
