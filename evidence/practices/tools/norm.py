# 官方prompting頁面的正規化：去掉前置資料、程式碼範例、連結網址與排版差異，留下「建議本身」的文字
import re, io, hashlib
KEEP = {"", "text", "xml", "txt", "markdown", "md", "json"}
def clean_inline(t):
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
    t = re.sub(r"\[((?:[^\[\]]|\[[^\]]*\])*)\]\([^)\s]*(?:\s\"[^\"]*\")?\)", r"\1", t)
    t = re.sub(r"</?(?:Tip|Note|Warning|Info|Card|CardGroup|Accordion|AccordionGroup|CodeGroup|Steps|Step|Tabs|Tab|section|br|Frame|Check|span|div|a|sup|p)\b[^>]*>", " ", t)
    t = t.translate({0x2019:39,0x2018:39,0x201c:34,0x201d:34,0x2013:45,0x2014:45,0x00a0:32,0x2011:45,0x2026:None})
    t = re.sub(r"\\([\\`*_{}\[\]()#+\-.!<>|~])", r"\1", t)
    t = t.replace("**","").replace("__","")
    return re.sub(r"\s+", " ", t).strip()
def blocks(raw):
    """回傳 [(章節路徑, 種類, 文字, 起始行)]；種類：p 內文、s 範例prompt"""
    L = raw.replace("\r\n","\n").split("\n"); n = len(L); i = 0
    # 前置資料（可能前面還有一行鏡像自己加的標題）
    for k in range(min(n,8)):
        if L[k].strip()=="---":
            for j in range(k+1, min(n,k+14)):
                if L[j].strip()=="---" and any(x.startswith(("title:","url:","description:","source_url:")) for x in L[k+1:j]):
                    i = j+1; break
            break
    out=[]; path=["","","",""]; cg=0; buf=[]; bl=None
    def flush():
        nonlocal buf, bl
        if buf:
            t=clean_inline(" ".join(buf))
            if t and t not in ("Copy page","---"): out.append((" > ".join(x for x in path if x),"p",t,bl))
        buf=[]; bl=None
    while i<n:
        l=L[i]; s=l.strip()
        if "<CodeGroup" in l: flush(); cg=1; i+=1; continue
        if "</CodeGroup" in l: cg=0; i+=1; continue
        m=re.match(r"^\s*(`{3,})\s*([\w#+-]*)(.*)$", l)
        if m:
            flush(); f=m.group(1); lang=m.group(2).lower(); st=i+1; i+=1; body=[]
            while i<n and not re.match(r"^\s*"+f+r"\s*$", L[i]): body.append(L[i]); i+=1
            i+=1
            if not cg and lang in KEEP:
                t=re.sub(r"\s+"," "," ".join(body)).strip(); t=t.translate({0x2019:39,0x2018:39,0x201c:34,0x201d:34,0x2013:45,0x2014:45,0x00a0:32})
                if t: out.append((" > ".join(x for x in path if x),"s",t,st))
            continue
        if cg: i+=1; continue
        h=re.match(r"^(#{1,5})\s+(.*)$", s)
        if h:
            flush(); d=len(h.group(1)); t=clean_inline(h.group(2))
            if d>=2:
                path[d-2]=t
                for k in range(d-1,4): path[k]=""
                out.append((" > ".join(x for x in path if x),"h",t,i+1))
            i+=1; continue
        a=re.search(r'<(?:Accordion|section|Step|Tab|Card)[^>]*title="([^"]*)"', l)
        if a: flush(); out.append((" > ".join(x for x in path if x),"t",clean_inline(a.group(1)),i+1))
        if not s: flush(); i+=1; continue
        if re.match(r"^(\*|-|\d+\.)\s", s) or s.startswith("|"): flush()
        if bl is None: bl=i+1
        buf.append(s); i+=1
    flush(); return out
def sents(t):
    t=re.sub(r"\s+"," ",t)
    p=re.split(r"(?<=[.!?:])\s+(?=[\"'(\[<A-Z0-9*-])", t)
    return [x.strip() for x in p if x.strip()]
def key(s): return re.sub(r"[^a-z0-9]+"," ",s.lower()).strip()
def load(p): return io.open(p,encoding="utf-8",errors="replace").read()
def items(raw):
    r=[]
    for sec,k,t,ln in blocks(raw):
        if k in("h","t"): r.append((sec,k,t,ln)); continue
        for s in sents(t):
            if key(s): r.append((sec,k,s,ln))
    return r
def words(its): return sum(len(t.split()) for _,k,t,_ in its if k in("p","s"))
def digest(its): return hashlib.sha256("\n".join(k+"|"+key(t) for _,k,t,_ in its).encode()).hexdigest()
