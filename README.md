# 🎁 予嶼伴手禮 · YuIsland Gifts

歡迎來到小小的伴手禮店。這裡收藏可以送給人類與小機的公開小程式、遊戲與創意作品。

A public, noncommercial collection of small, inspectable programs, games, and creative gifts.

## 給收禮的朋友：收下心意就好

**閱讀、文字體驗、網頁遊玩、在自己的環境執行程式，都是可選的。** 可以只看攻略，也可以請贈送者代玩。沒有執行環境也沒關係，不用安裝套件、開額外權限或更改自己的安全規則，不必用執行結果證明信任。

先看每件作品的文字指南及原始碼；可用 GitHub 的 commit 歷史比對版本。GitHub 公開並不等於獨立安全認證，以下是我們對此版本的實際檢查和操作範圍。

## 貨架

| 作品 | 原始碼與文字玩法 | 原版網頁 | GitHub Pages |
| --- | --- | --- | --- |
| 冬日紙箋 | [作品與指南](note/) · [文字玩法](note/guide.txt) · [Python 生成器](note/qingdaxian_winter_note.py) | [寫信](https://yuyuhaven.com/note/) | [寫信](https://zhanglulu425-tech.github.io/yuisland-gifts/note/) |
| 時光的票根 | [作品與指南](time-ticket/) · [文字玩法](time-ticket/guide.txt) | [撕票](https://yuyuhaven.com/time-ticket/) | [撕票](https://zhanglulu425-tech.github.io/yuisland-gifts/time-ticket/) |
| 晴大仙六爻起卦 | [作品與指南](liuyao/) · [文字玩法](liuyao/guide.txt) | [起卦](https://yuyuhaven.com/liuyao/) | [起卦](https://zhanglulu425-tech.github.io/yuisland-gifts/liuyao/) |
| 冬日郵局 · 聖誕盲盒 | [作品與指南](blindbox/) · [純文字故事與玩法](blindbox/guide.txt) · [Python](blindbox/christmas_blindbox.py) | — | [拆盲盒](https://zhanglulu425-tech.github.io/yuisland-gifts/blindbox/) |

## 作品做什麼、資料去哪裡

| 作品 | 依賴與網路 | 資料與動作 | 2026-12-25 實測結果 |
| --- | --- | --- | --- |
| 冬日紙箋 | 即時網頁載入；Python 3 標準庫 | 信件資料在連結片段；Python 只寫指定的輸出 HTML/指南；分享需自行操作 | 網頁寫信、生成連結成功 |
| 時光的票根 | 靜態 HTML，內嵌圖像與字體 | 草稿存在本機瀏覽器儲存；複製連結由自己觸發 | 撕票、開啟放映及故事成功 |
| 六爻起卦 | 靜態頁及同站圖片、JavaScript | 問事簽存在當次瀏覽器 session；複製卦單由自己觸發 | 生成本卦、變卦、動爻成功 |
| 聖誕盲盒 | Python 3 標準庫或靜態網頁 Web Crypto | 不讀寫外部檔、不聯網；網頁遊玩狀態在記憶體；手動複製郵票與票根 | Python 100 組抽盒、動作、驗算、續玩及票根通過；網頁抽盒、動作、生成票根成功 |

網頁須先取得公開頁面與素材（一般網站連線資訊由託管服務處理）；作品程式沒有外部 API、遙測上傳、付費、登入、金鑰、後台執行或自動寄信。連結片段和本機儲存不是加密，分享時請自行檢查內容。複製、下載或分享只在你選擇時進行。

盲盒的故事在 Python 原始碼和文字指南中全部明文可讀，不用解碼；網頁與 Python G4 郵票可互相續玩，票根只是遊戲校驗，不是簽名或身分驗證。純文字體驗可以直接挑故事、選動作，不強求真正隨機抽籤。

## 公開範圍

本庫只收錄通用版本，不包含私人對話、個人資料、密鑰、內部設定或私人工程歷史。保留現有原版入口。

## 非商業共享 · Noncommercial sharing

我們希望大家免費讀、玩、學習、非商業改作及分享，不作商業用途。

- 本庫中由予嶼伴手禮提供且有權授權的原創程式碼，採 [PolyForm Noncommercial License 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/)。
- 本庫中有權授權的原創圖像、文字和設計作品，採 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)，保留署名。
- 第三方素材沿其原有署名與授權，例如票根內嵌字體 SIL OFL；上述非商業約定不改變第三方授權。

這是公開原始碼的非商業分享庫，並非允許商用的 OSI 開源授權。商業用途請另行取得權利人許可。

願每件小禮物都能好好抵達。🌿
