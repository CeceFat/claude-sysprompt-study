"""把目標版本中「沒有逐字前例」的行再分成：小幅改寫（與任一更早行相似度>=0.8）與真正新增。
用法：python -I newness.py <target> <older files...>

相似度是 difflib 的 ratio()。逐段全算很慢，所以先用長度與字母計數算出每一對的上限，由高到低比；
上限已經不高於目前最佳值時就停。這只省時間，不改變結果。
"""
import collections, difflib, os, sys
def lines(p):
    return [l.strip() for l in open(p, encoding="utf-8").read().split("\n") if l.strip()]
def best_ratio(ln, pool):
    c = collections.Counter(ln)
    cand = []
    for o, co in pool.items():
        if abs(len(o) - len(ln)) < 0.6 * len(ln) + 20:
            cand.append((2.0 * sum((c & co).values()) / (len(ln) + len(o)), o))
    cand.sort(key=lambda t: -t[0])
    best = 0
    for upper, o in cand:
        if upper <= best:
            break
        best = max(best, difflib.SequenceMatcher(None, ln, o, autojunk=False).ratio())
    return best
target = sys.argv[1]
old = []
for p in sys.argv[2:]:
    if os.path.abspath(p) != os.path.abspath(target):
        old.extend(lines(p))
pool = {o: collections.Counter(o) for o in dict.fromkeys(old)}
tot = verb = edit = new = 0
news = []
for ln in lines(target):
    w = len(ln.split()); tot += w
    if ln in pool:
        verb += w; continue
    best = best_ratio(ln, pool)
    if best >= 0.8:
        edit += w
    else:
        new += w; news.append((w, round(best, 2), ln))
print(os.path.basename(target), "total", tot, "| verbatim %d (%.1f%%) | minor-edit %d (%.1f%%) | new %d (%.1f%%)" % (verb, 100*verb/tot, edit, 100*edit/tot, new, 100*new/tot))
for w, b, ln in news:
    print("   new %4d w (best sim %.2f): %s" % (w, b, ln[:110]))
