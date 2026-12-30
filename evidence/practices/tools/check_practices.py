"""官方建議那一邊的查核。預設只讀證據包與網頁，不連網。

1. threads.json：每段條文引文逐字見於所引的版本檔，日期和檔名一致，引用的紀錄編號都存在。
2. 網頁：每個「原文」連結都是 changes.json 或 migration.json 裡某一筆的連結，提示的日期也一致；
   migration.json 的每個論點都指到清單裡的某一版，日期和那一版相同。
3. data/practices.js 和 changes.json 裡重要度2、3的紀錄逐筆相同。
4. 摘要裡沒有長串英文（連續8個英文詞以上，可能是照抄官方原文）。
5. 重算站上用到的數字：版本數、紀錄數、關聯分布、日期差、否定詞密度。
6. 加 --online N：prompting頁與搬遷指南各抽N個鏡像版本重新下載，核對SHA-256（鏡像固定在commit上，雜湊不會變；
   網站存檔的雜湊是轉成文字之後的檔案，要先用 html2md.py 轉檔才對得上，這裡不查）。

用法：python -I -B check_practices.py <repo_root> [--online N]
"""
import collections
import datetime
import glob
import hashlib
import html
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = sys.argv[1]
P = os.path.join(ROOT, "evidence", "practices")
read = lambda *a: io.open(os.path.join(*a), encoding="utf-8").read()
load = lambda f: json.loads(read(P, f))
REV, CH, TH, MG = load("revisions.json"), load("changes.json"), load("threads.json"), load("migration.json")
BY = {c["id"]: c for c in CH}
fails = 0


def fail(*a):
    global fails
    fails += 1
    print("   FAIL", *a)


def version_date(name):
    m = re.search(r"__(\w+)_(\d+)_(\d{4})__", name)
    return datetime.datetime.strptime(" ".join(m.groups()), "%B %d %Y").strftime("%Y-%m-%d")


print("1. 對照資料")
cache, nq = {}, 0
for t in TH:
    for s in t["prompt_steps"]:
        if s["file"] not in cache:
            cache[s["file"]] = read(ROOT, "evidence", "versions", s["file"])
        for part in re.split(r"\s*(?:…|\.\.\.)\s*", s["quote"]):
            if part:
                nq += 1
                if part not in cache[s["file"]]:
                    fail(t["id"], s["date"], "引文不在版本檔：", part[:80])
        if version_date(s["file"]) != s["date"]:
            fail(t["id"], s["date"], "日期和檔名不符", s["file"])
    for s in t["doc_steps"]:
        for u in s["uids"]:
            if u not in BY:
                fail(t["id"], "沒有這一筆紀錄", u)
print("   %d條、條文引文%d段、文件%d步、條文%d步" % (len(TH), nq, sum(len(t["doc_steps"]) for t in TH), sum(len(t["prompt_steps"]) for t in TH)))

print("2. 網頁上的「原文」連結")
urls = collections.defaultdict(set)
for c in CH:
    urls[c["url"]].add(c["date"])
# 清單外的一版：2026-10-31只改了用藥區塊的標題列（適用模型由一個擴大到九個），比對時不看標題列，所以沒有列進259版；內容記在S4-14
urls["https://github.com/thevibeworks/claude-code-docs/blob/9599b8dd47eef594b1165a887169f56792d4d6f0/content/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md?plain=1#L1073"].add("2026-10-31")
MV = {(v["repo"], v["sha"], v["path"]): v["seen"] for v in MG["versions"]}
used = set()
for c in MG["claims"]:
    urls[c["url"]].add(c["date"])
    m = re.match(r"https://github\.com/([^/]+/[^/]+)/blob/(\w{40})/([^?]+)\?plain=1#L\d+$", c["url"])
    seen = MV.get(m.groups()) if m else None
    if not seen:
        fail(c["id"], "論點沒有指到清單裡的版本", c["url"][:120])
    elif "%s-%s-%s" % (seen[:4], seen[4:6], seen[6:8]) != c["date"]:
        fail(c["id"], "日期和版本不符", c["date"], seen)
for p in sorted(glob.glob(os.path.join(ROOT, "*.html"))):
    h = io.open(p, encoding="utf-8").read()
    n = 0
    for block in re.findall(r'<span class="src">(.*?)</span>', h, re.S):
        for attrs in re.findall(r"<a ([^>]*)>", block):
            u = html.unescape(re.search(r'href="([^"]*)"', attrs)[1])
            if "' +" in u:
                continue
            d = re.search(r'title="(\d{4}-\d\d-\d\d)', attrs)
            n += 1
            used.add(u)
            if u not in urls:
                fail(os.path.basename(p), "連結不在紀錄裡", u[:120])
            elif d and d[1] not in urls[u]:
                fail(os.path.basename(p), "提示的日期不符", d[1], sorted(urls[u]))
    if n:
        print("   %-16s %d個" % (os.path.basename(p), n))

print("   搬遷指南：%d頁%d個版本、%d個論點（站上沒用到的：%s）" % (
    len({v["page"] for v in MG["versions"]}), len(MG["versions"]), len(MG["claims"]),
    "、".join(c["id"] for c in MG["claims"] if c["url"] not in used) or "無"))

print("3. 改版紀錄頁的資料檔")
js = read(ROOT, "data", "practices.js")
rows = json.loads(re.search(r"window\.PRACTICES=(\[.*\]);", js, re.S)[1])
pub = {c["id"]: c for c in CH if c["importance"] >= 2}
if {r[0] for r in rows} != set(pub):
    fail("編號不一致", sorted({r[0] for r in rows} ^ set(pub))[:10])
for r in rows:
    c = pub.get(r[0])
    if c and [r[1], r[5], r[6], r[7], r[8], r[11]] != [c["date"], c["importance"], c["before"], c["after"], c["reason"], c["url"]]:
        fail("內容不一致", r[0])
print("   %d筆" % len(rows))

print("4. 摘要裡的長串英文")
RUN = re.compile(r"(?:\b[A-Za-z][A-Za-z'’\-]*\b[ ,]+){7,}[A-Za-z'’\-]+")
texts = [(c["id"], k, c[k]) for c in CH for k in ("before", "after", "reason")]
texts += [(t["id"], k, t[k]) for t in TH for k in ("one_line_zh", "now_zh", "relation_zh", "cause_zh", "limits_zh")]
texts += [(c["id"], "summary", c["summary"]) for c in MG["claims"]]
for i, k, s in texts:
    m = RUN.search(s or "")
    if m:
        fail(i, k, m[0][:120])
print("   查了%d段" % len(texts))

print("5. 數字")
rel = collections.Counter(t["relation"] for t in TH)
print("   頁面%d、版本%d（鏡像%d、網站存檔%d）、主頁%d版" % (
    len({r["page"] for r in REV}), len(REV), sum(r["source"] != "wayback" for r in REV), sum(r["source"] == "wayback" for r in REV),
    sum(r["page"] == "claude-prompting-best-practices" for r in REV)))
print("   紀錄%d、上站%d、寫明原因%d、點名模型%d" % (len(CH), len(pub), sum(bool(c["reason"]) for c in pub.values()), sum(bool(c["models"]) for c in pub.values())))
print("   關聯", dict(rel))
day = datetime.date.fromisoformat
for a, b, w in (("2026-05-28", "2026-07-24", "精簡指令"), ("2026-07-24", "2026-09-01", "清單規則"), ("2026-10-07", "2026-10-15", "用藥區塊")):
    print("   %s %s → %s 隔%d天" % (w, a, b, (day(b) - day(a)).days))
NEG = re.compile(r"\b(?:not|no|never|avoid(?:s|ing)?|cannot)\b|n['’]t\b", re.I)
for f in ("claude-opus-4__May_22_2025__default.txt", "claude-opus-5__July_24_2026__default.txt", "claude-opus-5-6__December_21_2026__default.txt", "claude-sonnet-5-6__December_21_2026__default.txt"):
    s = read(ROOT, "evidence", "versions", f)
    print("   否定詞／千字 %-50s %.1f" % (f[:-4], len(NEG.findall(s)) * 1000 / len(s.split())))

if "--online" in sys.argv:
    import random
    import urllib.request
    n = int(sys.argv[sys.argv.index("--online") + 1])
    print("6. 重新下載prompting頁與搬遷指南各%d個鏡像版本" % n)
    pool = [r for r in REV if r["source"] != "wayback"]
    pool = random.sample(pool, n) + [dict(v, url="https://github.com/%s/blob/%s/%s" % (v["repo"], v["sha"], v["path"])) for v in random.sample(MG["versions"], n)]
    for r in pool:
        u = r["url"].split("?")[0].replace("https://github.com/", "https://raw.githubusercontent.com/").replace("/blob/", "/")
        b = urllib.request.urlopen(u, timeout=30).read()
        ok = hashlib.sha256(b).hexdigest() == r["sha256"]
        print("   ", "相同" if ok else "不同", r["page"], r["seen"])
        if not ok:
            fail(u)

print("\nfailures:", fails)
sys.exit(1 if fails else 0)
