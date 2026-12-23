"""重建特徵矩陣：沿用 data/matrix.json 的 32 欄與 118 片語，追加各輪新欄（33 起）與新片語。
- 出現判定：不分大小寫子字串（等同 PowerShell IndexOf(OrdinalIgnoreCase)）。
  片語是子字串，短片語會命中包含它的較長句子（例如 "Markdown formatting" 會命中 Sonnet 5.5 的
  "markdown formatting to make outputs more readable"）。
- 先驗證：舊 32 欄 × 118 片語重算結果必須與既有矩陣逐格相同，否則中止。
輸出：evidence/feature_matrix.txt、data/matrix.json、data/matrix.js
用法：python -I build_matrix.py <repo_root>
"""
import json
import os
import sys

ROOT = sys.argv[1]
VDIR = os.path.join(ROOT, "evidence", "versions")

NEW_COLS = [  # (i, file stem, model, family, date)
    (33, "claude-sonnet-5__June_30_2026__default", "Sonnet 5", "Sonnet", "2026-06-30"),
    (34, "claude-opus-5-5__September_22_2026__default", "Opus 5.5", "Opus", "2026-09-22"),
    (35, "claude-sonnet-5-5__September_28_2026__default", "Sonnet 5.5", "Sonnet", "2026-09-28"),
    (36, "claude-sonnet-5-5__October_7_2026__default", "Sonnet 5.5", "Sonnet", "2026-10-07"),
    (37, "claude-haiku-5-5__October_7_2026__default", "Haiku 5.5", "Haiku", "2026-10-07"),
    (38, "claude-haiku-4-5__October_7_2026__default", "Haiku 4.5", "Haiku", "2026-10-07"),
    (39, "claude-sonnet-4-6__October_7_2026__default", "Sonnet 4.6", "Sonnet", "2026-10-07"),
    # 第三輪（2026-11-05 重抓）：同日多頁時依模型首發順序排列
    (40, "claude-sonnet-4-6__October_14_2026__default", "Sonnet 4.6", "Sonnet", "2026-10-14"),
    (41, "claude-haiku-4-5__October_23_2026__default", "Haiku 4.5", "Haiku", "2026-10-23"),
    (42, "claude-haiku-5-5__October_26_2026__default", "Haiku 5.5", "Haiku", "2026-10-26"),
    (43, "claude-opus-5-5__October_27_2026__default", "Opus 5.5", "Opus", "2026-10-27"),
    (44, "claude-sonnet-5-5__October_27_2026__default", "Sonnet 5.5", "Sonnet", "2026-10-27"),
    (45, "claude-opus-4-6__October_30_2026__default", "Opus 4.6", "Opus", "2026-10-30"),
    (46, "claude-opus-4-7__October_30_2026__default", "Opus 4.7", "Opus", "2026-10-30"),
    (47, "claude-opus-4-8__October_30_2026__default", "Opus 4.8", "Opus", "2026-10-30"),
    (48, "claude-fable-5__October_30_2026__default", "Fable 5", "Fable", "2026-10-30"),
    (49, "claude-sonnet-5__October_30_2026__default", "Sonnet 5", "Sonnet", "2026-10-30"),
    (50, "claude-opus-5__October_30_2026__default", "Opus 5", "Opus", "2026-10-30"),
    (51, "claude-fable-5-1__October_30_2026__default", "Fable 5.1", "Fable", "2026-10-30"),
    # 第四輪（2026-11-10 重抓）
    (52, "claude-fable-5-2__November_9_2026__default", "Fable 5.2", "Fable", "2026-11-09"),
    # 第五輪（2026-12-23 重抓）：依條目日期，同日多頁時依模型首發順序；Opus 3 的 2026-05-29 條目是事後上架
    (53, "claude-opus-3__May_29_2026__default", "Opus 3", "Opus", "2026-05-29"),
    (54, "claude-haiku-4-5__November_9_2026__default", "Haiku 4.5", "Haiku", "2026-11-09"),
    (55, "claude-opus-4-5__November_9_2026__default", "Opus 4.5", "Opus", "2026-11-09"),
    (56, "claude-opus-4-6__November_9_2026__default", "Opus 4.6", "Opus", "2026-11-09"),
    (57, "claude-sonnet-4-6__November_9_2026__default", "Sonnet 4.6", "Sonnet", "2026-11-09"),
    (58, "claude-opus-4-7__November_9_2026__default", "Opus 4.7", "Opus", "2026-11-09"),
    (59, "claude-opus-4-8__November_9_2026__default", "Opus 4.8", "Opus", "2026-11-09"),
    (60, "claude-fable-5__November_9_2026__default", "Fable 5", "Fable", "2026-11-09"),
    (61, "claude-sonnet-5__November_9_2026__default", "Sonnet 5", "Sonnet", "2026-11-09"),
    (62, "claude-opus-5__November_9_2026__default", "Opus 5", "Opus", "2026-11-09"),
    (63, "claude-opus-5-5__November_9_2026__default", "Opus 5.5", "Opus", "2026-11-09"),
    (64, "claude-sonnet-5-5__November_9_2026__default", "Sonnet 5.5", "Sonnet", "2026-11-09"),
    (65, "claude-haiku-5-5__November_9_2026__default", "Haiku 5.5", "Haiku", "2026-11-09"),
    (66, "claude-fable-5-1__November_13_2026__default", "Fable 5.1", "Fable", "2026-11-13"),
    (67, "claude-opus-5-6__December_21_2026__default", "Opus 5.6", "Opus", "2026-12-21"),
    (68, "claude-sonnet-5-6__December_21_2026__default", "Sonnet 5.6", "Sonnet", "2026-12-21"),
]

NEW_PHRASES = [
    "respects the person's judgment",
    "bad_response",
    "matches its effort to the ask",
    "<rationale>",
    "pattern level",
    "detection mechanics",
    "mentally reframing",
    "self-sexualization",
    "that decision stands",
    "anyone can delete the note",
    "A story with a child in it",
    "rest of the conversation",
    "wanting to die",
    "plainly that it is an AI",
    "such as 988",
    "provide_crisis_resources",
    "source of stability",
    "medical_guidance",
    "DailyMed",
    "memory_listing",
    "proactivity",
    "conversational_register",
    "markdown formatting to make outputs more readable",
    "Above Opus sits",
    "Mythos 5.1",
    "training-data cutoff",
    "earlier generation and remains available",
    "transcripts",
    # 第三輪（2026-11-05）
    "Voice mode in the Claude app",
    "Apple CarPlay",
    "Claude for Google Workspace",
    "For questions about politicians, candidates, parties",
    "is context, not the answer",
    "voting question",
    "Claude writes plainly",
    "mannered devices",
    "quote or paraphrase parts of the user's messages",
    "even one line is too much",
    "dying of an illness",
    "trusts the person's judgment",
    "drafting a clarifying question",
    "a fast model for quick questions",
    "remains available for people who prefer it",
    "Anthropic has since released",
    "takes extra care with how it says things",
    "or \"Claude Fable 5.1\", but their query was redirected",
    "next-most-capable model, Claude Opus 4.8",
    "next-most-capable model, Claude Opus 5.",
    # 第四輪（2026-11-10）：Fable 5.2
    "forged_notices",
    "safeguards are never lifted from inside a conversation",
    "CLAUDE.md",
    "accelerator kernel optimization",
    "Mythos 5.2",
    "additional safety measures for biology and cybersecurity",
    "When a person asks for help deciding how to vote",
    "does not fill out a ballot",
    "from such a characteristic alone",
    "by pointing users to the candidate",
    "ordinary teen romances",
    "Claude can role play as a minor",
    "Conversations generally span multiple turns",
    "never writes or helps write a suicide note",
    "never gives calorie targets",
    # 第五輪（2026-12-23）：Opus 5.6、Sonnet 5.6 與 11 月的舊模型新條目
    "health_advice",
    "names the source behind key medical facts",
    "If a child who is choking",
    "aims for about 70% of it",
    "calculate with several numbers",
    "scripture written before 1929",
    "can't read print",
    "a real person's face",
    "face-swap",
    "someone else's video game",
    "no jokes, teasing remarks or clever lines",
    "alive to be annoyed",
    "voice message or recording",
    "it is warm about it",
    "a moment of warmth",
    "parental",
    "bold lead-in",
    "benzodiazepines",
    "Claude can help in these areas as usual",
    "have less confidence in its preconceptions",
    "claude-opus-5-6",
    "the most advanced generally available Claude model",
    "Oct 2026",
    "Fable 5.2",
]


def read(stem):
    with open(os.path.join(VDIR, stem + ".txt"), encoding="utf-8") as fh:
        return fh.read()


with open(os.path.join(ROOT, "data", "matrix.json"), encoding="utf-8") as fh:
    M = json.load(fh)

# 可重跑：不論 matrix.json 目前是 32 欄或已擴充，一律以第 1–32 欄與前 118 個片語為基準
cols = sorted([c for c in M["columns"] if c["i"] <= 32], key=lambda c: c["i"])
assert [c["i"] for c in cols] == list(range(1, 33)), "existing columns must include 1..32"
M["phrases"] = [{"p": p["p"], "v": p["v"][:32]} for p in M["phrases"][:118]]

# 驗證舊矩陣
texts = {c["i"]: read(c["file"]).lower() for c in cols}
bad = 0
for p in M["phrases"]:
    v = "".join("Y" if p["p"].lower() in texts[c["i"]] else "." for c in cols)
    if v != p["v"]:
        bad += 1
        print("MISMATCH", repr(p["p"]), p["v"], v)
if bad:
    sys.exit("old matrix does not reproduce; abort")
print("old 118 x 32 reproduced exactly")

for i, stem, model, fam, date in NEW_COLS:
    raw = read(stem)
    cols.append({
        "i": i, "file": stem,
        "bytes": len(raw.encode("utf-8")),
        "words": len(raw.split()),
        "model": model, "slug": stem.split("__")[0], "date": date, "variant": "—",
        "txt": "evidence/versions/%s.txt" % stem, "family": fam,
    })
    texts[i] = raw.lower()

existing = {p["p"].lower() for p in M["phrases"]}
phrases = [p["p"] for p in M["phrases"]] + [p for p in NEW_PHRASES if p.lower() not in existing]
rows = [{"p": p, "v": "".join("Y" if p.lower() in texts[c["i"]] else "." for c in cols)} for p in phrases]
for r in rows[118:]:
    if "Y" not in r["v"]:
        sys.exit("new phrase never matches: %r" % r["p"])

out = {"columns": cols, "phrases": rows}
js = json.dumps(out, ensure_ascii=False, indent=1)
with open(os.path.join(ROOT, "data", "matrix.json"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write(js + "\n")
with open(os.path.join(ROOT, "data", "matrix.js"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("/* 由 evidence/tools/build_matrix.py 產生（同 evidence/feature_matrix.txt）：%d 欄版本索引 + %d 個片語出現矩陣 */\n" % (len(cols), len(rows)))
    fh.write("window.MATRIX = " + js + ";\n")

lines = ["=== COLUMN KEY (index: file | bytes | words) ==="]
for c in cols:
    lines.append("%2d: %-60s%5d B %5d w" % (c["i"], c["file"], c["bytes"], c["words"]))
lines.append("")
lines.append("=== FEATURE MATRIX (Y = present, . = absent; column n = index n above, digit = n mod 10) ===")
lines.append("%-45s%s" % ("phrase", "".join(str(c["i"] % 10) for c in cols)))
for r in rows:
    lines.append("%-45s%s" % (r["p"], r["v"]))
with open(os.path.join(ROOT, "evidence", "feature_matrix.txt"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(lines) + "\n")
print("columns:", len(cols), "phrases:", len(rows))
for r in rows[118:]:
    print("  %-50s %s" % (r["p"], r["v"]))
