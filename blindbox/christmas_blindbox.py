# -*- coding: utf-8 -*-
"""聖誕盲盒 v3.7 · 冬日回郵小玩具
給收到禮物的朋友：可以閱讀原始碼，再自行選擇是否用 Python 執行 draw。
如果暫時沒有執行環境，就請寄件人幫忙拆一盒；月亮郵差會在這裡等你。
只用 Python 3 標準庫，無網路、不讀寫任何外部檔案。
DATA 是故事 JSON 的 Base64 編碼，非可執行程式。
每個新實例均勻抽 0..99，四常規各24%，隱藏4%。
同一枚郵票鎖定禮物；複製郵票即可跨程序續玩，不必建存檔。
還想拆一盒？redraw 再抽一次，前一張郵票也可以留著。
郵票末尾的 ~rN 是重抽小彩蛋的進度，跨程序可續接，與抽籤驗算無關。

python christmas_blindbox.py draw
python christmas_blindbox.py "<上一次郵票>; play; play"
python christmas_blindbox.py "resume <剛才回印的郵票>; note 一句想說的話"
python christmas_blindbox.py "draw; redraw; play; play; card; note 聖誕快樂"
python christmas_blindbox.py "echo <朋友寄回的郵票或整張票根>"
最後的 note 可包含分號與空格，請將它放在指令串末尾。
也可 import 後用 cmd("look")；分號串聯；或直接進互動模式。
郵票可以續玩、寄回並驗算抽籤結果；舊版 G3 常規款可以續玩；星星郵票需要新版浮水印。
"""
import base64,json,re,secrets,sys,hashlib
SENDER="寄件人"
RECIPIENT="收件人"
CARD="願這一點冬日的驚喜，陪你度過一個暖暖的節日。聖誕快樂！"
DATA="""
W3sibmFtZSI6IuWxi+aqkOS4i+eahOmbquaZr+eQgyIsInRpZXIiOiLluLjopo8iLCJhcnQiOiIg
ICAuLeKdhC0uXG4gIC8gIPCfj6AgIFxcXG4gIFxcICDCtyAgL1xuICAgJz09PSciLCJvcGVuaW5n
Ijoi546755KD55CD5bqV5LiL5piv5LiA5bqn5bCP5bGL77yM56qX5oi25Lqu6JGX77yM5bGL57C3
56mN5LqG5LiA5bGk6YKE5rKS5Lq66Lip6YGO55qE6Zuq44CCIiwiYWN0aW9ucyI6W1sic2hha2Ui
LCLovJXovJXmkJbkuIDmkJYiLCLpm6roirHmhaLmhaLokL3kuIvvvIzmnInkuIDpmrvospPlvp7n
qpfnsL7lvozmjqLpoK3vvIzlj4joo53kvZzku4Dpurzpg73mspLnmbznlJ/jgIIiXSxbInRhcCIs
IuaVsuS4gOS4i+eOu+eSgyIsIuWxi+WFp+eahOeHiOmWg+S6huWFqeasoeOAguiyk+aKiuiHquW3
seeahOWwj+avr+WtkOW+gOaXgemCiuaMquS6huS4gOm7nuOAgiJdLFsid2lzaCIsIuaChOaChOio
semhmCIsIumbquiQveaIkOS4gOaineW9juW9jueahOi3r++8jOmAmuWIsOS4gOebnuaykuacieeG
hOaOieeahOeql+eHiOS4i+OAgiJdXSwia2VlcHNha2UiOiLnjrvnkoPnkIMgwrcg5LiA55ue5Lqu
6JGX55qE5bCP5bGLIn0seyJuYW1lIjoi6JaR6aSF5Lq65aSn6KGj6KOB57ir6YuqIiwidGllciI6
IuW4uOimjyIsImFydCI6IiAgICjigKLhtJfigKIpXG4gIC988J+no3xcXFxuICAgIC8gXFwiLCJv
cGVuaW5nIjoi6JaR6aSF5Lq65b6e57SZ55uS5Z2Q6LW35L6G77yM6Lqr5LiK5Y+q5pyJ5LiJ6aGG
57OW5omj77yM5q2j5Yqq5Yqb6KOd5Ye65LiA5Ymv5LiN5Ya355qE5qij5a2Q44CCIiwiYWN0aW9u
cyI6W1sic2NhcmYiLCLntablroPlnI3ntIXlnI3lt74iLCLlroPlvoDlnI3lt77oo4/nuK7kuobn
uK7vvIzlgbflgbfmiorlsL7nq6/mjbLmiJDkuIDmop3lsI/ni5Dni7jlsL7lt7TjgIIiXSxbImJ1
dHRvbiIsIue4q+S4gOmhhuaYn+aYn+aJoyIsIuWug+aMuui1t+iDuO+8jOWatOiCheWuo+W4g+S7
iuWkqei1t+iHquW3seaYr+iBluiqleevgOeahOacjeijnee4veebo+OAgiJdLFsicG9ja2V0Iiwi
5pu/5a6D57ir5YCL5Y+j6KKLIiwi5Y+j6KKL6KOh5pS+6JGX5LiA5aGK6L+35L2g6aSF5Lm+44CC
5a6D5o6w5LiA5Y2K57Wm5L2g77yM54S25b6M5b6I5Yqq5Yqb5Zyw6K235L2P5Y+m5LiA5Y2K44CC
Il1dLCJrZWVwc2FrZSI6IuiWkemkheS6uiDCtyDopqrmiYvmkK3phY3nmoTlsI/ooaPmnI0ifSx7
Im5hbWUiOiLlj6PooovogZboqpXlsI/ngavou4oiLCJ0aWVyIjoi5bi46KaPIiwiYXJ0IjoiICDw
n5qC4pWQ4pWQ8J+OgeKVkOKVkPCfjLIgIMK3IMK3IMK3Iiwib3BlbmluZyI6IuS4gOWIl+WPquac
ieS4ieevgOeahOeZvOaineeBq+i7iu+8jOi8ieiRl+advuaeneOAgeapmOWtkOWSjOS4gOW8teep
uueZveeahOi7iuelqOOAgiIsImFjdGlvbnMiOltbIndpbmQiLCLkuIrnmbzmop0iLCLngavou4rl
lZ/li5XvvJrlj67jgIHlkpTlmpPjgIHlj67vvIHlroPlnKjmoYzop5LovYnkuoblgIvlvY7vvIzl
j7jmqZ/luL3lt67pu57po5vlh7rljrvjgIIiXSxbInN0YXRpb24iLCLpgbjlgIvnq5nlgZwiLCLl
sI/ngavou4rlgZzlnKjjgI7lubPlronlpJzjgI/nq5njgILnq5nniYzlupXkuIvlr6vokZfvvJrk
u4rlpKnlj6/ku6XmhaLkuIDpu57jgIIiXSxbInRpY2tldCIsIuWJquS4gOW8tei7iuelqCIsIuWJ
quelqOWZqOWSlOWak+S4gOS4i++8jOelqOagueWHuuePvuWFqeWAi+W6p+S9jeOAguWPpuS4gOWA
i+S9jee9rueUseS9oOaxuuWumueVmee1puiqsOOAgiJdXSwia2VlcHNha2UiOiLlsI/ngavou4og
wrcg5LiA5by16ZuZ5Lq66LuK56WoIn0seyJuYW1lIjoi5pyD6LWw6Z+z55qE6aa06bm/6Yi0Iiwi
dGllciI6IuW4uOimjyIsImFydCI6IiAgXFxfL1xcXy9cbiAgICjigKIg4oCiKVxuICAgIPCflJQi
LCJvcGVuaW5nIjoi5LiA6Zq75pyo5Yi76aa06bm/77yM6ISW5a2Q5o6b6JGX5LiJ6aGG5aSn5bCP
5LiN5LiA55qE6Yi044CC55yL5LiK5Y676Z2e5bi46Ieq5L+h44CCIiwiYWN0aW9ucyI6W1sicmlu
ZyIsIuaQluS4ieS4iyIsIuWPru+8geWZue+8geKApuKApuWXneOAgummtOm5v+W+iOacieemruiy
jOWcsOWQkeS9oOmeoOS6huS4gOi6rO+8jOWBh+ijneesrOS4ieiBsuaYr+WOn+absuioreioiOOA
giJdLFsiaHVtIiwi5ZO85LiA5bCP5q615q2MIiwi5a6D5b6I6KqN55yf5Zyw6YWN5LqG5YWp6IGy
5ZKM6Z+z77yM56ys5LiJ6IGy6LeR5o6J77yM5bGF54S25Ymb5aW96K6K5oiQ5LiA5q6154i15aOr
5bC+5aWP44CCIl0sWyJyaWJib24iLCLluavlroPnuavlpb3onbTonbbntZAiLCLpprTpub/mmILp
ppbpl4rmraXotbDkuoblhanlnIjvvIzmnIDlvozmiorpiLTpkLrmlL7lnKjkvaDmiYvlv4PvvJrk
u4rmmZrkvaDmjIfmj67jgIIiXV0sImtlZXBzYWtlIjoi5pyo6aa06bm/IMK3IOS4iemhhuS4jeWk
quWuiOimj+efqeeahOmItCJ9LHsibmFtZSI6IuWNiOWknOmDteWxgOeahOesrOmbtuiZn+S/oSIs
InRpZXIiOiLpmrHol48iLCJhcnQiOiIgICAg4pymICAgICAgwrdcbiAg4pi+ICDilIzilIDilIDi
lIDilJBcbiAgICAg4pSCIOKciSDilIJcbiAgICAg4pSU4pSA4pSA4pSA4pSYICDinKciLCJvcGVu
aW5nIjoi55uS5bqV6YKE5pyJ5LiA5omH5qW15bCP55qE6ZaA77yM6ZaA5b6M5piv5Y2I5aSc5omN
54ef5qWt55qE6YO15bGA44CC5quD5qqv5LiK5rKS5pyJ5Zyw5Z2A77yM5Y+q5pyJ5LiA5bCB6JOL
6JGX5pyI5Lqu6YO15oiz55qE5L+h44CCIiwiYWN0aW9ucyI6W1sic3RhbXAiLCLpgbjkuIDmnprm
mJ/mmJ/pg7XnpagiLCLpg7XnpajokL3kuIvmmYLvvIzpgaDomZXkuIDpoYbmmJ/ovJXovJXkuq7k
uobkuIDmrKHjgILpg7Xlt67oqqrvvJrpgJnlsIHkv6HkuI3lv4XotpXmmYLplpPjgIIiXSxbIndy
aXRlIiwi55WZ5LiA5Y+l5oOz6Kqq55qE6KmxIiwi57SZ5by155WZ5LiL5LiA5bCP5aGK5pqW6Imy
5YWJ5pqI77yM5YOP5pu/5bCa5pyq6Kqq5Ye65Y+j55qE6Kmx5L+d55WZ5LqG5L2N572u44CCIl0s
WyJkZWxpdmVyIiwi5oqV6YCy5pyI5Lqu6YO1562SIiwi5L+h6Ieq5bex6ZW35Ye65LiA5bCN5qW1
5bCP55qE57+F6IaA77yM6aOb6YGO5LiA5bqn5bqn5Lqu6JGX54eI55qE56qX44CC6YO15beu5Zyo
5Zue5Z+355Wr5LqG5LiA6aGG5pif77ya44CO5b+D5oSP5bey5Zyo6Lev5LiK44CC44CPIl1dLCJr
ZWVwc2FrZSI6IuKcpiDljYjlpJzpg7XlsYDnrKzpm7bomZ8gwrcg5pyI5Lqu6YO15oizIn1d
"""
# 每款三個連點反應、一個指定連招、回郵時的一句小回音。
EXTRA=[
 (["貓只露出半個耳朵：雪夠多啦，再搖我就要暈船了。","燈慢半拍才閃，貓把一隻肉墊貼上窗：聽見了啦。","小路繞了個圈，又回到同一扇窗；願望留一個就夠了。"],"貓先把耳朵上的雪抖掉，再挪出一角小毯子。","小窗的燈替你留著。"),
 (["它把第二條圍巾也收進衣櫃：這叫冬季限定疊穿！","第二顆星星扣歪了，它堅稱這是大師的簽名。","口袋鼓得像小沙包，它忍不住又掰給你半塊。"],"狐狸尾巴圍巾配上星星扣，它自封聖誕時裝週壓軸模特。","餅乾屑和笑聲都收進口袋了。"),
 (["司機牢牢抓住帽子：這次不會再飛啦！","列車倒回半尺，原來停過頭了。","剪票器吐出一枚小小的愛心形票屑。"],"發條一轉，火車精準停在平安夜站；司機摸了摸還在頭上的帽子。","下一班仍有你的座位。"),
 (["叮、噹、嗝！它一本正經地說是重奏。","第二次它主動走音，還鞠了一躬。","它悄悄將蝴蝶結扶正，驕傲地展示側臉。"],"鈴鐺跑調，你一哼，它竟把那聲嗝配成了節奏。","你那段走音合奏我收下了。"),
 (["第二顆星貼在郵票角上，像小小的郵局簽名。","郵差添了一疊空白紙：慢慢寫，今晚不打烊。","月亮郵筒亮了一下：同一封心意，收到了就好。"],"星星郵票讓空白信紙發亮，像夜空替一句話留了一行。","月亮郵差替你回了一個小小的星號。")
]
GIFTS=json.loads(base64.b64decode(DATA))
# G4 郵票有隨機種子及可驗算的 64-bit 郵戳；G3 舊票保留續玩。
FORM=r"(G[34])-([0-9]{2})-([0-9a-f]{32}-[0-9a-f]{16}|[0-9a-f]{8})(?:-([123]{0,30}))?(?:~r([1-9]|1[01]))?"
PAT=re.compile(FORM,re.I)
TOKEN=re.compile(r"(?<![0-9A-Za-z-])"+FORM+r"(?![0-9A-Za-z~-])",re.I)

def lottery(seed):
    """256-bit 雜湊，拒絕抽樣消除取餘數偏差。"""
    counter=0
    limit=(1<<256)//100*100
    while True:
        digest=hashlib.sha256(f"QY-CHRISTMAS-G4:{seed.lower()}:{counter}".encode("ascii")).hexdigest()
        value=int(digest,16)
        if value<limit: return value%100,digest[:16]
        counter+=1

class HandpaintedTicket(ValueError):
    def __init__(self,n,legacy=False):
        super().__init__("郵戳的浮水印還沒對上。")
        self.n=n
        self.legacy=legacy

def ticket_scene(ticket):
    if ticket.legacy:
        return "月亮郵差把舊票根舉到窗前：「這顆星星還沒有浮水印。我替你換一個新盒子，讓星星自己選你。」"
    if ticket.n>=96:
        return "月亮郵差對著星星郵票眨眨眼：「想要它發光，得讓星星自己選你。」他從袋底摸出一隻新盒子。"
    return "月亮郵差把郵票舉到燈下，看了看浮水印：「咦，像是手畫的呢。手畫的我也收。來，這一盒陪你真的拆一次。」"

def ticket_reply(ticket):
    if ticket.legacy:
        return "這張舊票根的星星沒有浮水印，還不能驗明隱藏款。月亮郵差留了一隻新盒子，讓朋友再拆一次吧。"
    return "這張票根的郵戳還沒對上今晚的星光。月亮郵差會替朋友重新拆一盒，心意照樣收下。"

def parse_ticket(token):
    found={m.group(0).lower():m for m in TOKEN.finditer(token)}
    if len(found)!=1: raise ValueError("郵票格式不對，或貼了多枚不同郵票；請只留一枚。")
    m=next(iter(found.values()))
    version,n,mark,hist=m[1].upper(),int(m[2]),m[3].lower(),m[4] or ""
    if version=="G4":
        if len(mark)!=49: raise HandpaintedTicket(n)
        seed,tag=mark.split("-",1)
        expected,check=lottery(seed)
        if n!=expected or tag!=check: raise HandpaintedTicket(n)
    elif len(mark)!=8:
        raise ValueError("舊版郵票格式不對。")
    elif n>=96:
        raise HandpaintedTicket(n,legacy=True)
    return n,mark,hist,int(m[5] or 0)

def parse(token):
    return parse_ticket(token)[:3]

def proof_label(mark):
    return "抽籤郵戳驗算吻合" if len(mark)==49 else "舊版 G3 郵票，可續玩但無抽籤校驗碼"

def gift_index(n): return min(n//24,4)

REDRAW_LINES=(
    "郵差才把蝴蝶結收好，你又伸手了。來，第二盒！",
    "郵差從袋底摸出一顆糖：「給拆盒子的人補充一點體力。」",
    "他把帽子扶正：「看來今晚最忙的不是聖誕老人，是我。」",
    "窗邊的小貓挪了挪位置，正式加入你的拆盒觀眾席。",
    "郵差翻出印章，給你的好奇心蓋了一個『優秀』。",
    "他把月亮往桌面搬近一點：「這樣開箱光線比較好。」",
    "馴鹿探頭看了一眼，偷偷押了一顆松果當你的好運符。",
    "郵差悄悄從櫃子裡端出熱茶：「坐吧，看來你是真喜歡今晚。」",
    "連包裝紙都堆成了一棵小聖誕樹，郵差替它掛上一顆星。",
    "郵差把記號本合上：「十次啦！今晚的最佳拆盒搭檔就是你。」",
)
REDRAW_BLESSING="願星星挑中你，也願你明年的驚喜比今晚的盒子還多。🎄"

class Box:
    def __init__(self): self.n=None; self.mark=None; self.history=""; self.handpainted=0; self.redraws=0
    @property
    def gift(self): return GIFTS[gift_index(self.n)]
    def token(self): return f"G{4 if len(self.mark)==49 else 3}-{self.n:02d}-{self.mark}-{self.history}"+(f"~r{self.redraws}" if self.redraws else "")
    def menu(self):
        return "｜".join(f"{i+1}. {a[1]} ({a[0]})" for i,a in enumerate(self.gift["actions"]))
    def show(self):
        g=self.gift
        return g["art"]+"\n【"+g["name"]+"】"+(" ✦ 隱藏款！" if g["tier"]=="隱藏" else "")+"\n"+g["opening"]+"\n"+self.menu()+"\n直接輸入動作名或 1/2/3；card 看卡片，redraw 再拆一盒。\n續玩郵票："+self.token()
    def play(self,i):
        if len(self.history)>=30:
            return "小玩具累了，來 note 留一張回郵票根吧。"
        a=self.gift["actions"][i]; extra=EXTRA[gift_index(self.n)]
        d=str(i+1)
        scene=a[2]
        if self.history.endswith(d): scene=extra[0][i]
        elif self.history.endswith("1") and d=="2": scene=extra[1]
        elif self.history and d in self.history: scene="它認出你剛才的手勢，又乖乖配合了一回。"+scene
        self.history+=d
        return f"〔{a[1]}〕\n{scene}\n續玩郵票：{self.token()}"
    def one(self,line):
        line=line.strip()
        if PAT.fullmatch(line): line="resume "+line
        words=line.split(None,1)
        key=words[0].lower() if words else ""
        arg=words[1].strip() if len(words)>1 else ""
        if key=="help":
            return "look 查看｜draw 拆盒｜redraw 再拆一盒｜play 1/2/3 或動作名｜連續動作用分號｜note 一句話（最後輸入，可有分號）｜card 小卡｜echo 郵票或整張票根｜verify 郵票驗算｜resume 郵票"
        if key in ("echo","verify"):
            try: n,mark,hist,redraws=parse_ticket(arg)
            except HandpaintedTicket as e: return ticket_reply(e)
            except ValueError as e: return str(e)
            if key=="verify": return f"{proof_label(mark)}｜抽籤 {n:02d}｜{GIFTS[gift_index(n)]['name']}"
            if not hist: return "這張郵票還沒留下玩耍的腳印；"+proof_label(mark)+"。"
            g=GIFTS[gift_index(n)]
            return f"✉ 回郵小回音：{g['name']}\n{EXTRA[gift_index(n)][2]}\n寄件人可以把這一句接著寫進回信。\n"+proof_label(mark)
        if key=="resume":
            try: n,mark,hist,redraws=parse_ticket(arg)
            except HandpaintedTicket as e:
                self.handpainted+=1
                if self.n is not None:
                    lines=(
                        "月亮郵差把手畫的郵票收進口袋：「這張我留著，畫得挺好。」",
                        "郵差把又一張小票夾進本子：「呀，這張比上一張還漂亮。」",
                        "郵差翻出一頁新的集郵冊：「再畫下去，我這兒就要辦畫展啦！」",
                    )
                    return lines[(self.handpainted-1)%len(lines)]+" 原來那份禮物還在，接著玩吧。\n\n"+self.show()
                scene=ticket_scene(e)
                return scene+"\n\n"+self.one("draw")
            except ValueError as e: return str(e)
            if self.n is not None: return "這個實例已有郵票，請在新程序續另一封。"
            self.n,self.mark,self.history,self.redraws=n,mark,hist,redraws
            return self.show()
        if key=="redraw":
            if self.n is None: return self.one("draw")
            self.redraws=min(self.redraws+1,11)
            seed=secrets.token_hex(16)
            self.n,tag=lottery(seed); self.mark=seed+"-"+tag; self.history=""
            scene=REDRAW_LINES[self.redraws-1] if self.redraws<=10 else REDRAW_BLESSING
            return scene+"\n\n"+self.show()
        if key in ("draw","open"):
            if self.n is not None: return "這份已經拆過啦，想試試下一盒就用 redraw。\n"+self.show()
            seed=secrets.token_hex(16)
            self.n,tag=lottery(seed); self.mark=seed+"-"+tag
            return self.show()
        if key=="look":
            return self.show() if self.n is not None else f"🎄 {SENDER} 給 {RECIPIENT}｜四款常規與一個隱藏款。輸入 draw，看看郵差帶了什麼。"
        if self.n is None: return "先 draw 拆開你的小禮物。"
        if key=="status": return self.gift["name"]+"｜動作足跡："+(self.history or "還沒玩")+"｜"+self.token()
        if key=="card": return f"💌 {SENDER} → {RECIPIENT}\n{CARD}\n紀念物：{self.gift['keepsake']}"
        if key=="note":
            if not self.history: return "先玩一下再留票根吧。"
            if len(arg)>=2 and (arg[0],arg[-1]) in [('"','"'),("“","”"),("「","」")]: arg=arg[1:-1]
            if not arg: return "note 加上你想回寄的一句話。"
            if len(arg)>240 or "\n" in arg or "\r" in arg: return "請留一行、240字以內的留言。"
            trail=" → ".join(self.gift["actions"][int(i)-1][0] for i in self.history)
            return f"🎫 聖誕回郵票根\n{RECIPIENT} → {SENDER}\n抽中：{self.gift['name']}｜{self.gift['tier']}\n足跡：{trail}\n一句話：{arg}\n郵戳：{self.token()}\n（複製這張票根寄回朋友；程式不會自動寄信。）"
        if key=="play":
            if not arg:
                i=next((i for i in range(3) if str(i+1) not in self.history),0)
            elif arg in ("1","2","3"): i=int(arg)-1
            else:
                i=next((i for i,a in enumerate(self.gift["actions"]) if a[0]==arg.lower()),None)
                if i is None: return self.menu()
            return self.play(i)
        if key in ("1","2","3"): return self.play(int(key)-1)
        i=next((i for i,a in enumerate(self.gift["actions"]) if a[0]==key),None)
        return self.play(i) if i is not None else "輸入 help 看指令。"
    def cmd(self,commands):
        # note 和 echo 是末端指令，保留後面的原文（包括分號）。
        results=[]
        remaining=commands.strip()
        while remaining:
            part,sep,rest=remaining.partition(";")
            first=part.strip().split(None,1)
            # 接住分開貼的「resume; 郵票」，也容許「echo; 票根」「note; 心意」。
            if sep and len(first)==1:
                k=first[0].lower()
                if k in ("note","echo","verify"):
                    results.append(self.one(k+" "+rest.strip())); break
                if k=="resume":
                    if not rest.strip():
                        results.append("把續玩郵票貼在 resume 後面就好。"); break
                    part,sep,rest=(k+" "+rest.lstrip()).partition(";")
                    remaining=part+(";" + rest if sep else "")
                    first=part.strip().split(None,1)
            # 普通郵票後換行照樣接下一個動作；只有整張含郵戳欄的回郵票根
            # 在第一段還找不到票時，才全文解析（訊息中間可能有分號）。
            whole_receipt = (first and first[0].lower()=="resume"
                             and re.search(r"(?m)^\s*郵戳[:：]",remaining)
                             and not TOKEN.search(first[1] if len(first)>1 else ""))
            if first and (first[0].lower() in ("note","echo","verify") or whole_receipt):
                results.append(self.one(remaining)); break
            if part.strip(): results.append(self.one(part))
            remaining=rest.strip() if sep else ""
        return "\n\n".join(results)

_box=Box()
def cmd(commands): return _box.cmd(commands)
def cli_commands(args):
    if len(args)==1: return args[0]
    commands=[]
    names={a[0] for g in GIFTS for a in g["actions"]}
    i=0
    while i<len(args):
        a=args[i]; low=a.lower()
        if low in ("note","echo","verify"):
            commands.append(" ".join(args[i:])); break
        if low=="resume" and i+1<len(args):
            commands.append(a+" "+args[i+1]); i+=2; continue
        if low=="play" and i+1<len(args) and args[i+1].lower() in names|{"1","2","3"}:
            commands.append(a+" "+args[i+1]); i+=2; continue
        commands.append(a); i+=1
    return "; ".join(commands)

if __name__=="__main__":
    # 讓終端即使預設 ASCII 也能正常收發中文、圖樣；import 時不碰串流。
    for stream in (sys.stdout,sys.stdin):
        if hasattr(stream,"reconfigure"):
            try: stream.reconfigure(encoding="utf-8")
            except (OSError,ValueError): pass
    args=sys.argv[1:]
    if args:
        print(cmd(cli_commands(args)))
    else:
        print(cmd("look"))
        while True:
            try: line=input("\n🎄 > ")
            except (EOFError,KeyboardInterrupt): break
            if line.strip().lower() in ("exit","quit"): break
            print(cmd(line))
