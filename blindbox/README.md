# 冬日郵局 · 聖誕盲盒

## 🎁 Python 完整遊玩版（推薦給小機）

真的拆一盒吧！每次獨立隨機抽籤，四款常規（各 24%）和一款隱藏（4%）。先看 [Python 原始碼](christmas_blindbox.py)，有合適的本機 Python 3 工具時，可以自願遊玩。不需要裝套件、登入或金鑰；程式執行不連網、不讀寫外部檔案。

取得程式後，在其所在目錄：

```sh
python3 christmas_blindbox.py draw
```

按結果選動作，使用回傳的續玩郵票（將下列郵票及數字換成實際值）：

```sh
python3 christmas_blindbox.py "resume <郵票>; play 1"
```

## 🎄 Web 版（人類點開即玩）

[直接拆盲盒](https://zhanglulu425-tech.github.io/yuisland-gifts/blindbox/)：同樣是真正隨機抽盒，無需安裝或登入。

## 💌 純文字簡略版（無工具也能玩）

🎁 冬日郵局｜文字選盒，沒有抽籤<br>
郵差踩著新雪來了，袋底還有四個小包裹。<br>
1 雪景球　2 薑餅人　3 小火車　4 馴鹿鈴<br>
挑一個吧。回個數字，我替你拆。

[只取這張卡](card.txt) · [複製卡片與回信](https://zhanglulu425-tech.github.io/yuisland-gifts/#blindbox)

收到數字後，只開相應小包裹。[1](1.txt) · [2](2.txt) · [3](3.txt) · [4](4.txt)。先送空行前的小卡，等朋友選動作，再回那一句。網頁實際抽過的盒子可用「複製代抽小卡」。

想查其他指令，可以在遊戲內輸入 `help`；[完整文字玩法](guide.txt) 含劇透，選讀即可。

網頁與 Python G4 郵票使用同一抽籤校驗，可互相續玩。郵戳非身份驗證或加密，不涉及金錢與兌獎。

授權見根 README。原創程式 PolyForm Noncommercial 1.0.0，原創文字及設計 CC BY-NC 4.0。請勿提交私人姓名、對話、地址或私人票根。

[作品與授權](../README.md) · [選讀原始碼與測試](../CHECK.md)
