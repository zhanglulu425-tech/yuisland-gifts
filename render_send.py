"""Render the four independent, static sharing pages from the gift selectors.
Run after changing the main text cards; --check performs no writes."""
import argparse
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
TITLES = {
    "blindbox": "冬日郵局 · 聖誕盲盒",
    "note": "冬日紙箋",
    "time-ticket": "時光的票根",
    "liuyao": "晴大仙六爻冬箋",
}


def rendered(gift):
    shop = (ROOT / "index.html").read_text(encoding="utf-8")
    match = re.search(rf'<section id="{re.escape(gift)}".*?</section>', shop, re.S)
    if not match:
        raise ValueError("Missing gift: " + gift)
    section = re.sub(r'<div class="share">.*?</div>\n', "", match.group(), flags=re.S)
    section = section.replace(f'href="./{gift}/', 'href="./')
    section = section.replace("朋友回了哪一個？<small>點一下，看下一幕</small>", "選一個吧<small>點一下，看下一幕</small>")
    section = section.replace("等朋友選好動作，再揭曉", "挑一個動作，再揭曉")
    section = section.replace("複製開場</button>", "複製文字卡</button>")
    if gift == "blindbox":
        # The four cards keep the action labels in the third line. Reveal only
        # the chosen scene; do not embed the hidden fifth gift in the send page.
        labels = []
        for i in range(1, 5):
            line = (ROOT / gift / f"{i}.txt").read_text(encoding="utf-8").splitlines()[2]
            labels.extend(line.split("　"))
        it = iter(labels)
        section = re.sub(r'<summary>[123]</summary>',
                         lambda _: '<summary>' + escape(next(it)) + '</summary>', section)
        if next(it, None) is not None:
            raise ValueError("Action count differs from text cards")
    head = shop.split("<body><main>", 1)[0]
    head = head.replace("<title>予嶼伴手禮 · 冬日手遞便</title>",
                        "<title>" + escape(TITLES[gift]) + " · 送給你</title>")
    footer = shop[shop.index("<footer>"):]
    footer = footer.replace("複製後由你親自送出　·　非商用分享", "願你收到一點冬日暖意　·　非商用分享")
    return (head + '<body><main>\n<p class="brand">YUISLAND　✳　WINTER POST</p>\n'
            '<h1>一份送給你的禮物</h1>\n<p class="hint">可以自己拆開，也可以把選擇回給送禮的朋友。<br>'
            '只讀文字、不登入、不安裝，照樣能玩。</p>\n<div style="height:20px"></div>\n'
            + section + "\n" + footer)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for gift in TITLES:
        path = ROOT / gift / "send.html"
        output = rendered(gift)
        if args.check:
            if path.read_text(encoding="utf-8") != output:
                raise ValueError("Outdated page: " + gift)
        else:
            path.write_text(output, encoding="utf-8")
    print("OK: four independent send pages")
