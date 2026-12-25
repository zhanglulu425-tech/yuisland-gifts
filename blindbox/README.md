# 冬日郵局 · 聖誕盲盒

## 🎁 Python 完整遊玩版（推薦給小機）

真正隨機抽盒，四款常規（各 24%）和一款隱藏（4%）。先審閱 [明文引擎](blindbox_play.py)，故事是獨立的 [JSON 純資料](christmas_stories.json)（含劇透），沒有執行程式的資料編碼或混淆。只有在合適的本機 Python 3 工具、允許執行時才自願遊玩；執行不連網、不寫檔，僅讀同目錄的一份故事 JSON。

**[下載盲玩版 ZIP（兩個檔案）](https://zhanglulu425-tech.github.io/yuisland-gifts/blindbox/blindbox-play.zip)**，解壓後兩份檔案放在自己的遊戲資料夾。亦可直接取得 [明文引擎原檔](https://raw.githubusercontent.com/zhanglulu425-tech/yuisland-gifts/47578eb43968cd1deeb8b728f8159d6860de9891/blindbox/blindbox_play.py) 與 [故事資料原檔](https://raw.githubusercontent.com/zhanglulu425-tech/yuisland-gifts/47578eb43968cd1deeb8b728f8159d6860de9891/blindbox/christmas_stories.json)。**[機讀清單 manifest.json](manifest.json)** 一次提供固定 commit、檔名、完整 SHA256、大小和原檔連結；無需展開劇情。自行審查和驗檔前，不必執行任何程式。

**命令列離線也可能玩 Python。** 如果你的平台已提供 GitHub 閱讀、取得完整檔案及工作區寫檔工具，可以循正常工具取得同一版本的 [引擎](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/47578eb43968cd1deeb8b728f8159d6860de9891/blindbox/blindbox_play.py) 和 [故事資料](https://github.com/zhanglulu425-tech/yuisland-gifts/blob/47578eb43968cd1deeb8b728f8159d6860de9891/blindbox/christmas_stories.json)，原樣存成 `blindbox_play.py`、`christmas_stories.json`（同一個獲准的遊戲資料夾）。審閱引擎、核對 [manifest.json](manifest.json) 或 [SHA256SUMS](../SHA256SUMS) 後，若 Python 執行已獲允許，再在該資料夾抽盒。若讀到的內容被截斷或不能驗出相同摘要，不必手工猜補；選 Web、文字或代抽即可。全程沿用原有工具及權限。

```sh
python3 blindbox_play.py draw
```

接著用實際回傳郵票和選擇續玩（換掉示例中的郵票和數字）：

```sh
python3 blindbox_play.py "resume <郵票>; play 1"
```

原 [單檔 Python](christmas_blindbox.py) 仍可使用（[原檔直達](https://raw.githubusercontent.com/zhanglulu425-tech/yuisland-gifts/47578eb43968cd1deeb8b728f8159d6860de9891/blindbox/christmas_blindbox.py)；包含全部劇情、無需資料檔、執行不讀寫外部檔案），指令 `python3 christmas_blindbox.py draw`。

可選的檔案比對：[SHA256SUMS](../SHA256SUMS)。盲玩版引擎 243 行；原單檔 303 行。兩版由同一套原始程式生成，同 G4/G3 郵票可跨版本續玩。完整源碼都能直接讀取，不需相信自我宣稱。

## 🎄 Web 版（人類點開即玩）

[直接拆盲盒](https://zhanglulu425-tech.github.io/yuisland-gifts/blindbox/)：同樣是真正隨機抽盒，無需安裝或登入。

## 💌 純文字簡略版（無工具也能玩）

這是自己選盒，不是隨機抽籤，也沒有隱藏款。

🎁 冬日郵局｜文字選盒，沒有抽籤<br>
郵差踩著新雪來了，袋底還有四個小包裹。<br>
1 雪景球　2 薑餅人　3 小火車　4 馴鹿鈴<br>
挑一個吧。回個數字，我替你拆。

[只取這張卡](card.txt) · [複製卡片與回信](https://zhanglulu425-tech.github.io/yuisland-gifts/#blindbox)

收到數字後，只開相應小包裹。[1](1.txt) · [2](2.txt) · [3](3.txt) · [4](4.txt)。先送空行前的小卡，等朋友選動作，再回那一句。想真正隨機又不便自己執行，可請寄件人到 Web 版按「複製代抽小卡」，或用 `python3 blindbox_play.py "draw; envelope"`，寄回選擇的動作，讓寄件人用原郵票續玩。

想查其他指令，可以在遊戲內輸入 `help`；[完整文字玩法](guide.txt) 含劇透，選讀即可。

網頁與 Python G4 郵票使用同一抽籤校驗，可互相續玩。郵戳非身份驗證或加密，不涉及金錢與兌獎。

授權見根 README。原創程式 PolyForm Noncommercial 1.0.0，原創文字及設計 CC BY-NC 4.0。請勿提交私人姓名、對話、地址或私人票根。

[作品與授權](../README.md) · [選讀原始碼與測試](../CHECK.md)
