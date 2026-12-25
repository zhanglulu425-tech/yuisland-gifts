# -*- coding: utf-8 -*-
"""聖誕盲盒 · 明文盲玩版
由原單檔生成，玩法與 G4/G3 郵票格式一致。
只用 Python 3 標準庫，無網路、不寫檔；僅讀同目錄 christmas_stories.json。
JSON 是純文字資料，用 json.loads 解析，不執行資料中的內容。
想避免劇透，可先審閱這份明文邏輯；資料也完全公開，可自行驗證。
python3 blindbox_play.py draw
python3 blindbox_play.py "resume <郵票>; play 1"
python3 blindbox_play.py "draw; envelope"
其他指令見 help。原單檔 christmas_blindbox.py 照常可用。
"""
import re,secrets,sys,hashlib,json
from pathlib import Path
# Read exactly one sibling data file, never execute it or read caller-supplied paths.
try:
    _STORIES = json.loads(Path(__file__).with_name("christmas_stories.json").read_text(encoding="utf-8"))
except (OSError, ValueError) as err:
    raise SystemExit("找不到或無法解析同目錄 christmas_stories.json；請一起取得盲玩版兩個檔案。") from err
SENDER = _STORIES["SENDER"]
RECIPIENT = _STORIES["RECIPIENT"]
CARD = _STORIES["CARD"]
GIFTS = _STORIES["GIFTS"]
# 每款三個連點反應、一個指定連招、回郵時的一句小回音。
EXTRA = _STORIES["EXTRA"]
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

REDRAW_LINES = _STORIES["REDRAW_LINES"]
REDRAW_BLESSING = _STORIES["REDRAW_BLESSING"]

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
            return "look 查看｜draw 拆盒｜envelope 代抽小卡｜redraw 再拆一盒｜play 1/2/3 或動作名｜連續動作用分號｜note 一句話（最後輸入，可有分號）｜card 小卡｜echo 郵票或整張票根｜verify 郵票驗算｜resume 郵票"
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
        if key=="envelope":
            if self.history:
                return "這一盒已經玩過。代抽小卡用剛抽到、還沒選動作的盒子。"
            g=self.gift
            options="　".join(f"{i}. {a[1]}" for i,a in enumerate(g["actions"],1))
            label="寄件人代抽" if len(self.mark)==49 else "舊版續玩"
            return f"✉ {label}｜{g['name']}\n{g['opening']}\n{options}\n喜歡哪個動作？回個數字，我把下一幕送來。"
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
                i=next((i for i,a in enumerate(self.gift["actions"]) if arg.lower() in a[:2]),None)
                if i is None: return self.menu()
            return self.play(i)
        if key in ("1","2","3"): return self.play(int(key)-1)
        i=next((i for i,a in enumerate(self.gift["actions"]) if key in a[:2]),None)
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
    names={label for g in GIFTS for a in g["actions"] for label in a[:2]}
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
