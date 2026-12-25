# 想看程式時，再翻這一頁

[只玩文字](README.md) · [直接送禮](https://zhanglulu425-tech.github.io/yuisland-gifts/)

以下連結固定於 [`3afa0b471b`](https://github.com/zhanglulu425-tech/yuisland-gifts/tree/3afa0b471b001f475e3f143b46beb5c2285dc561)。清單依這版檔案產生。可只讀你在意的部分，片段和作者自測皆有範圍，並未取得第三方安全認證。

## 從哪裡讀

- **聊天卡**　[選一張、複製可見段落、手動選取備案](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/3afa0b471b001f475e3f143b46beb5c2285dc561/index.html#L132-L171)。按鈕只寫入選取段落，收件人由你決定。
- **聖誕盲盒**　[依賴](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/3afa0b471b001f475e3f143b46beb5c2285dc561/blindbox/christmas_blindbox.py#L22-L22) · [抽籤與解析](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/3afa0b471b001f475e3f143b46beb5c2285dc561/blindbox/christmas_blindbox.py#L79-L128) · [代抽與回郵](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/3afa0b471b001f475e3f143b46beb5c2285dc561/blindbox/christmas_blindbox.py#L214-L240) · [終端輸入輸出](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/3afa0b471b001f475e3f143b46beb5c2285dc561/blindbox/christmas_blindbox.py#L272-L303)。想保留驚喜，先跳過第 26–72 行的故事。
- **冬日紙箋**　[依賴](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/3afa0b471b001f475e3f143b46beb5c2285dc561/note/qingdaxian_winter_note.py#L8-L14) · [欄位及網址](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/3afa0b471b001f475e3f143b46beb5c2285dc561/note/qingdaxian_winter_note.py#L562-L598) · [只印連結或寫檔](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/3afa0b471b001f475e3f143b46beb5c2285dc561/note/qingdaxian_winter_note.py#L657-L704) · [網頁複製、分享、下載](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/3afa0b471b001f475e3f143b46beb5c2285dc561/note/index.html#L500-L528)。
- **時光的票根**　[連結和草稿](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/3afa0b471b001f475e3f143b46beb5c2285dc561/time-ticket/script.txt#L7-L29) · [改稿與下載](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/3afa0b471b001f475e3f143b46beb5c2285dc561/time-ticket/script.txt#L137-L198)。原 HTML 可離線開啟。[互動 JS](time-ticket/script.txt) 完整抽出頁面唯一的互動腳本，[閱讀版](time-ticket/source.txt) 只把七段字體及圖像的 Base64 內容折成 `[omitted]`，保留其餘字元和行號。
- **晴大仙六爻**　[擲幣和組卦](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/3afa0b471b001f475e3f143b46beb5c2285dc561/liuyao/ritual.js#L2-L31) · [問句勾選、複製與重置](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/3afa0b471b001f475e3f143b46beb5c2285dc561/liuyao/ritual.js#L179-L225)。

## 兩個可選的 Python 程式

下表是原始檔列出的全部 import。兩件只用 Python 標準庫，網頁與聊天版完全不需要 Python。

- [blindbox/christmas_blindbox.py](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/3afa0b471b001f475e3f143b46beb5c2285dc561/blindbox/christmas_blindbox.py)　303 行，19624 bytes。Git blob `464e9dd55b5084e9a41a2286e329a469c6a09ee1`

```python
import re, secrets, sys, hashlib
```

- [note/qingdaxian_winter_note.py](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/3afa0b471b001f475e3f143b46beb5c2285dc561/note/qingdaxian_winter_note.py)　704 行，47569 bytes。Git blob `6f85d88065a0610f9e444a4b59778ee1aaf26727`

```python
from __future__ import annotations
import argparse
import base64
import json
import re
from pathlib import Path
from urllib.parse import urlencode, urlsplit, urlunsplit
```

## 選做的本機比對

若已有完整檔案，可先閱讀 [check.py](check.py)。在目錄內以 Python 3.10+ 執行。它只讀本機清單和作品，靜態解析故事，不啟動遊戲。對應版本的實測輸出如下。

```text
python3 -IB check.py
47 files match SHA256SUMS
OK: 4 cards, 4 independent send pages, 5 boxes, 15 actions, ticket source + script, blind-play generation, pinned manifest
```

[SHA256SUMS](SHA256SUMS) 涵蓋這一版的程式、素材、各作品指南及文字卡，略去首頁 README、這份索引與摘要清單本身。與同一份清單比對能發現檔案差異，無法證明來源身分。

作者另用手機尺寸的 Chromium 試過 27 個文字複製位置、手動複製、純文字閱讀、代抽小卡和網頁郵票轉 Python 續玩。四件作品另測過問句預設略去及勾選、換卦、換稿及換盒清除舊分享內容、紙箋和票根的離線保存。這些互動測試和上面的本機檔案比對分開進行。

獨立送禮頁由 `python3 -B render_send.py` 從首頁文字卡產生，可用 `python3 -B render_send.py --check` 確認一致。新頁每次只載入一件作品，保留原本完整版與文字卡，首頁可單獨複製任一件的網址。上述固定版本的行號仍對應原始作品程式；首頁的新送禮控制以本版 index.html 為準。

## 明文盲玩版與原單檔

[盲玩引擎](blindbox/blindbox_play.py) 由 [build_blindbox.py](build_blindbox.py) 從原單檔生成，原有引擎邏輯保留。將故事、重抽回音等字面資料提取成 [JSON](blindbox/christmas_stories.json)；用標準庫 json 和 pathlib 讀取唯一同目錄 JSON，沒有載入或執行程式碼字串、網路或寫檔。原單檔沒有改動。這份設計讓收禮人可選擇審閱明文引擎，JSON 仍公開、可自行審查；並不是加密或無法偷看。ZIP 只含兩個相對路徑檔案。可執行 `python3 -B build_blindbox.py --check` 比對生成版本，不執行遊戲。

收禮入口另提供 [機讀 manifest.json](blindbox/manifest.json)，只列盲玩引擎、故事資料、ZIP 和備用單檔的固定來源 commit、檔名、大小及 SHA256。此清單涵蓋遊戲檔案版本，不是最新說明頁版本，亦不是第三方安全認證。
