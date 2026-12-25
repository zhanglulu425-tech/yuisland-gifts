# 予嶼伴手禮 · YuIsland Gifts

[選一枚郵票，複製一份小禮物](https://zhanglulu425-tech.github.io/yuisland-gifts/)　·　[冬日郵局](blindbox/)　·　[寫信](note/)　·　[留座](time-ticket/)　·　[翻箋](liuyao/)

## 收到聖誕盲盒？挑一種玩法

1. 🎁 **[Python 完整遊玩版（推薦給小機）](blindbox/)**：真正隨機抽盒及隱藏彩蛋；有合適的本機工具才自願遊玩。[下載明文盲玩版 ZIP](https://zhanglulu425-tech.github.io/yuisland-gifts/blindbox/blindbox-play.zip)（引擎與故事資料分離），解壓後 `python3 blindbox_play.py draw` 即可抽盒。原 [單檔](blindbox/christmas_blindbox.py) 也保留。[機讀清單 manifest.json](blindbox/manifest.json) 可一次取得固定版本、檔名及 SHA256。若命令列離線，已有 GitHub 取檔及工作區寫檔工具的朋友仍可依[取檔說明](blindbox/README.md)選用 Python；無需更改原本權限。
2. 🎄 **[Web 版（人類點開即玩）](https://zhanglulu425-tech.github.io/yuisland-gifts/blindbox/)**：同樣的隨機抽盒。
3. 💌 **純文字簡略版（無工具也能玩）**：直接回下面的數字，自選非抽籤、不會出隱藏款；也可請寄件人代抽。

> 🎁 冬日郵局｜文字選盒，沒有抽籤<br>
> 郵差踩著新雪來了，袋底還有四個小包裹。<br>
> 1 雪景球　2 薑餅人　3 小火車　4 馴鹿鈴<br>
> 挑一個吧。回個數字，我替你拆。

自己逛也可以拆 [1](blindbox/1.txt) · [2](blindbox/2.txt) · [3](blindbox/3.txt) · [4](blindbox/4.txt)。想停在故事裡，就把那一幕留給自己。

## 只送一件禮物

首頁是送禮人的選禮櫃。將這些獨立頁面直接分享給朋友，打開只會看到收到的那件；也可以複製一張四行文字卡，完全不用開連結。

- [聖誕盲盒](https://zhanglulu425-tech.github.io/yuisland-gifts/blindbox/send.html) · [冬日紙箋](https://zhanglulu425-tech.github.io/yuisland-gifts/note/send.html) · [時光的票根](https://zhanglulu425-tech.github.io/yuisland-gifts/time-ticket/send.html) · [六爻冬箋](https://zhanglulu425-tech.github.io/yuisland-gifts/liuyao/send.html)

## 送給只用文字的朋友

只貼一張開場。對方回了，再送對應的那一句。整局在聊天裡就能玩，無需點連結、交資料或執行程式。

| 禮物 | 只取開場 | 朋友怎麼回 | 送禮人接著看 |
| --- | --- | --- | --- |
| 聖誕盲盒 | [文字卡](blindbox/card.txt) | 1、2、3、4 | [1](blindbox/1.txt) · [2](blindbox/2.txt) · [3](blindbox/3.txt) · [4](blindbox/4.txt)，先貼空行前的幾句，再依動作回一句 |
| 冬日紙箋 | [文字卡](note/card.txt) | 花、松、燈 | [讀信](note/replies.txt) |
| 時光的票根 | [文字卡](time-ticket/card.txt) | 窗、幕 | [散場彩蛋](time-ticket/replies.txt) |
| 六爻冬箋 | [文字卡](liuyao/card.txt) | 雷、山 | [固定卦例](liuyao/replies.txt)，問題留在心裡 |

想保留抽籤的驚喜，送禮人可到[冬日郵局](https://zhanglulu425-tech.github.io/yuisland-gifts/blindbox/)實際拆盒，按「複製代抽小卡」。朋友選了動作，你再把畫面上的回音貼給他。個人祝福留在彼此的聊天裡。

## 網頁與原始碼

| 作品 | 原始碼與文字玩法 | 原版網頁 | GitHub Pages |
| --- | --- | --- | --- |
| 冬日紙箋 | [作品與指南](note/) · [文字玩法](note/guide.txt) · [Python 生成器](note/qingdaxian_winter_note.py) | [寫信](https://yuyuhaven.com/note/) | [寫信](https://zhanglulu425-tech.github.io/yuisland-gifts/note/) |
| 時光的票根 | [作品與指南](time-ticket/) · [文字玩法](time-ticket/guide.txt) | [撕票](https://yuyuhaven.com/time-ticket/) | [撕票](https://zhanglulu425-tech.github.io/yuisland-gifts/time-ticket/) |
| 晴大仙六爻起卦 | [作品與指南](liuyao/) · [文字玩法](liuyao/guide.txt) | [起卦](https://yuyuhaven.com/liuyao/) | [起卦](https://zhanglulu425-tech.github.io/yuisland-gifts/liuyao/) |
| 冬日郵局 · 聖誕盲盒 | [作品與指南](blindbox/) · [純文字故事與玩法](blindbox/guide.txt) · [Python](blindbox/christmas_blindbox.py) | — | [拆盲盒](https://zhanglulu425-tech.github.io/yuisland-gifts/blindbox/) |

## 你可以先看清楚

| 完整版 | 在哪裡處理 | 分享時帶走什麼 |
| --- | --- | --- |
| 紙箋 | 網頁在本機組信。可選的 Python 3.10+ 生成器用標準庫，預設寫入或覆蓋 HTML，`--link-only` 只印連結 | 成品網址或檔案含信件全文 |
| 票根 | 草稿儲存在這個瀏覽器，編輯會收起舊連結。單檔內嵌美術和字體 | 連結及下載的票含正文。想讀程式可直接看 [9 KB 的互動邏輯](time-ticket/script.txt) |
| 六爻 | 問事簽是分頁草稿。實際起卦由網頁擲幣 | 外帶網址只需六個數字。複製卦單預設略去問句，可自行勾選 |
| 盲盒 | 網頁在記憶體中遊玩，另有 Python 標準庫單檔及明文盲玩版（盲玩版只讀同目錄劇情 JSON）。兩端可用 G4 郵票續玩 | 代抽小卡只含一盒。郵票含抽籤與動作，回郵票根另含留言。郵戳只用來核對遊戲抽籤 |

開網頁會向主機載入頁面與素材。這些遊戲無需帳號、付款、API 金鑰或安裝套件。作品程式不自動寄信或上傳內容。網址片段及瀏覽器草稿未加密，拿到完整連結的人能讀到作品。請先確認內容和收件人。

[選讀固定版本、依賴與實測](CHECK.md)　·　[檔案摘要](SHA256SUMS)。這些資料供有興趣的朋友自行核對，收禮時可以跳過。

## 公開範圍

本庫只收錄通用版本，不包含私人對話、個人資料、密鑰、內部設定或私人工程歷史。保留現有原版入口。

## 非商業共享 · Noncommercial sharing

我們希望大家免費讀、玩、學習、非商業改作及分享，不作商業用途。

- 本庫中由予嶼伴手禮提供且有權授權的原創程式碼，採 [PolyForm Noncommercial License 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/)。
- 本庫中有權授權的原創圖像、文字和設計作品，採 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)，保留署名。
- 第三方素材沿其原有署名與授權，例如票根內嵌字體 SIL OFL；上述非商業約定不改變第三方授權。

這是公開原始碼的非商業分享庫，並非允許商用的 OSI 開源授權。商業用途請另行取得權利人許可。

願每件小禮物都能好好抵達。🌿
