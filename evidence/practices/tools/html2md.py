# Wayback的HTML → 精簡Markdown（標題、段落、清單、程式碼區塊），供同一套正規化使用
import sys,io,os,re,glob
from html.parser import HTMLParser
sys.stdout.reconfigure(encoding="utf-8")
SKIP={"script","style","noscript","svg","nav","footer","button","aside","select","template"}
BLOCK={"header","p","li","tr","div","section","blockquote","ul","ol","table","details","summary","figure","td","th"}
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.out=[]; s.buf=""; s.skip=0; s.h=0; s.pre=0; s.prebuf=""; s.on=False; s.li=0; s.done=False
    def flush(s):
        t=re.sub(r"\s+"," ",s.buf).strip(); s.buf=""
        if t and s.on and not s.done:
            if re.match(r"(Was this page helpful|On this page|Assistant$|Responses are generated)",t): s.done = t.startswith("Was this page helpful"); return
            s.out.append(("- " if s.li else "")+t); s.li=0
    def handle_starttag(s,tag,a):
        if tag in SKIP: s.skip+=1; return
        if s.skip: return
        if tag=="pre": s.flush(); s.pre+=1; s.prebuf=""; return
        if s.pre:
            if tag=="br" or (tag=="span" and any(k=="class" and v and "line" in v.split() for k,v in a) and s.prebuf and not s.prebuf.endswith("\n")): s.prebuf+="\n"
            return
        if re.fullmatch(r"h[1-6]",tag): s.flush(); s.h=int(tag[1]); return
        if tag in BLOCK or (tag=="span" and ("data-as","p") in a): s.flush(); s.li = 1 if tag=="li" else (s.li if tag in("p","div","span") else 0)
        if tag=="br": s.buf+=" "
    def handle_endtag(s,tag):
        if tag in SKIP: s.skip=max(0,s.skip-1); return
        if s.skip: return
        if tag=="pre" and s.pre:
            s.pre-=1
            if s.on and not s.done and s.prebuf.strip(): s.out.append("```text\n"+s.prebuf.strip("\n")+"\n```")
            return
        if s.pre: return
        if re.fullmatch(r"h[1-6]",tag) and s.h:
            t=re.sub(r"[\u200b\s]+"," ",s.buf).strip(); s.buf=""
            if s.h==1: s.on=True
            if s.on and not s.done and t: s.out.append("#"*s.h+" "+t)
            s.h=0; return
        if tag in BLOCK: s.flush()
    def handle_data(s,d):
        if s.skip: return
        if s.pre: s.prebuf+=d
        else: s.buf+=d
def conv(p):
    x=P(); x.feed(io.open(p,encoding="utf-8",errors="replace").read()); x.flush(); return "\n\n".join(x.out)+"\n"
if __name__=="__main__":
    src,dst=sys.argv[1:3]; os.makedirs(dst,exist_ok=True); sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0])) or ".")
    n=0
    for p in sorted(glob.glob(src+"/*.html")):
        b=os.path.basename(p)[:-5]; s,t=b.split("__"); o=f"{dst}/wayback__{s}__{t[:8]}T{t[8:12]}__{t}.md"
        if os.path.exists(o) and os.path.getsize(o)>200: continue
        m=conv(p); io.open(o,"w",encoding="utf-8",newline="\n").write(m); n+=1
    print("轉換",n)
