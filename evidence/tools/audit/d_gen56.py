"""Numbers behind report/gen-5-5-to-5-6-diff-zh-TW.md that d_pair_sent.py does not give.

1. The sentences only in the 5.6 version of each pair, grouped by function. The grouping is by line
   number in the version file (RANGES below, set by hand after reading both prompts).
2. The sentences of each 5.6 prompt that no earlier version contains word for word, and how many of
   them are in both 5.6 prompts.

Usage: python -I -B d_gen56.py <repo_root> [list]     (`list` also prints the shared sentences)
"""
import os
import re
import subprocess
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")
import facts  # noqa: E402

ROOT = sys.argv[1]
OPUS, SONNET = "O5.6@261221", "S5.6@261221"
RANGES = {
    OPUS: [(31, 31, "training notice"), (1, 36, "product"), (37, 46, "child safety"), (47, 50, "weapons"),
           (51, 51, "drugs"), (52, 60, "copyright and reading out"), (61, 87, "visual works"),
           (88, 91, "real people: images and face-swap"), (92, 95, "ghost-writing"),
           (96, 108, "health and medicine"), (109, 124, "calculation and word limits"),
           (125, 133, "lists"), (134, 165, "suicide, self-harm, eating"), (166, 999, "other")],
    SONNET: [(1, 3, "choking"), (35, 35, "training notice"), (4, 36, "product"), (37, 46, "child safety"),
             (47, 50, "weapons"), (51, 53, "drugs"), (54, 60, "copyright and reading out"),
             (61, 64, "visual works"), (65, 68, "real people: images and face-swap"), (69, 73, "ghost-writing"),
             (74, 74, "risky personal decisions"), (75, 78, "warm refusals"), (79, 91, "health and medicine"),
             (92, 105, "warmth"), (106, 115, "lists"), (116, 168, "suicide, self-harm, eating"),
             (169, 203, "other"), (204, 206, "forged notices"), (207, 999, "suicide, self-harm, eating")],
}
SPLIT = re.compile(r"""(?<=[.!?])\s+(?=[A-Z"'(\[])|(?<=[.!?]["')\]])\s+(?=[A-Z"'(\[])""")


def only_in_b(a, b):
    out = subprocess.run([sys.executable, "-I", "-B", os.path.join(HERE, "d_pair_sent.py"), ROOT, a, b, "bonly"],
                         capture_output=True, encoding="utf-8", check=True).stdout
    rows = [re.match(r"^L(\d+)\s+<[^>]+>\s+(\d+)w \| ", l) for l in out.split("\n")]
    return [(int(m.group(1)), int(m.group(2))) for m in rows if m]


def sentences(v):
    out = []
    for line in v.text.split("\n"):
        if re.match(r"^\s*</?[a-z_]+>\s*$", line):
            continue
        for s in SPLIT.split(re.sub(r"^\s*(?:-|\d+\.)\s+", "", line.strip())):
            s = re.sub(r"\s+", " ", s.strip())
            if s:
                out.append(s)
    return out


for a, b in (("O5.5@261109", OPUS), ("S5.5@261109", SONNET)):
    rows = only_in_b(a, b)
    total = sum(w for _, w in rows)
    groups = OrderedDict()
    for line, w in rows:
        name = next(c for lo, hi, c in RANGES[b] if lo <= line <= hi)
        g = groups.setdefault(name, [0, 0])
        g[0] += 1
        g[1] += w
    print("== only in %s, not in %s: %d sentences, %d words" % (b, a, len(rows), total))
    for name, (n, w) in sorted(groups.items(), key=lambda x: -x[1][1]):
        print("   %-34s %3d sentences %5d words %5.1f%%" % (name, n, w, 100.0 * w / total))

vs, M = facts.load(ROOT)
L = facts.by_label(vs)
old = set()
for v in vs:
    if v.label not in (OPUS, SONNET):
        old.update(sentences(v))
fresh = {k: [s for s in sentences(L[k]) if s not in old] for k in (OPUS, SONNET)}
shared = set(fresh[OPUS]) & set(fresh[SONNET])
print("== sentences that no earlier version contains word for word")
for k in (OPUS, SONNET):
    print("   %s: %d sentences, %d words" % (k, len(fresh[k]), sum(len(s.split()) for s in fresh[k])))
print("   in both: %d different sentences, %d words" % (len(shared), sum(len(s.split()) for s in shared)))
if len(sys.argv) > 2:
    for s in dict.fromkeys(fresh[OPUS]):
        if s in shared:
            print("   -", s)
