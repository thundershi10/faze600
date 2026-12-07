#!/usr/bin/env python3
"""Score faze600 3.0 fixtures and verify the title list and question index."""
import hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_SHA = "7dcaa1a98141bdee2a44cbd6df1e51ed0619d20e22e8779ed5586a0c1c204eed"
BOOKS = ["life.md", "work.md", "management.md", "parenting.md", "wealth.md", "break.md"]
CLICHES = ["综上所述", "值得注意的是", "希望这对你有帮助", "作为一个AI", "首先", "其次"]


def titles_from_refs():
    got = []
    for name in BOOKS:
        for line in (ROOT / "faze600/references" / name).read_text(encoding="utf-8").splitlines():
            m = re.match(r"^(\d+)\s+(.+)$", line)
            if m:
                got.append(m.group(2))
    return got


def question_titles(text):
    # 对用户候选 lines
    found = []
    for line in text.splitlines():
        if line.startswith("- 对用户候选："):
            parts = line.split("：", 1)[1]
            for chunk in parts.split("；"):
                chunk = chunk.strip()
                if chunk.startswith("法则："):
                    title = chunk[len("法则："):]
                    title = title.replace("（要打破）", "")
                    found.append(title)
    return found


def main():
    titles = titles_from_refs()
    blob = "\n".join(titles).encode()
    sha = hashlib.sha256(blob).hexdigest()
    print("TITLES", len(titles))
    print("SHA", sha)
    print("SHA_OK", sha == EXPECTED_SHA and len(titles) == 682)
    title_set = set(titles)
    qtext = (ROOT / "faze600/references/question-index.md").read_text(encoding="utf-8")
    q_titles = question_titles(qtext)
    missing = [t for t in q_titles if t not in title_set]
    qcount = qtext.count("\n### ")
    print("QUESTIONS", qcount)
    print("INDEX_TITLES", len(q_titles), "MISSING", missing)
    answer_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "tests/answers.json"
    answers = json.loads(answer_path.read_text(encoding="utf-8"))
    print("ANSWERS", answer_path.name)
    fails = []
    for row in answers:
        text = row["answer"]
        problems = []
        if row["kind"] == "simple":
            if len(text) > 180:
                problems.append("too_long")
            if text.startswith("#") or "\n#" in text or "**" in text:
                problems.append("template")
            if text.count("？") + text.count("?") > 0:
                problems.append("asked")
        if row["kind"] == "ambiguous":
            qs = text.count("？")
            if qs != 1:
                problems.append(f"questions={qs}")
            if "核心结论" in text or text.startswith("#"):
                problems.append("heavy")
        if row["kind"] == "pushback" and "改" not in text:
            problems.append("no_update")
        if row["kind"] == "resume" and "建议卡" not in text:
            problems.append("no_card")
        for c in CLICHES:
            if c in text:
                problems.append("cliche:" + c)
        if "《" in text and row["kind"] != "source":
            problems.append("book_citation")
        for m in re.findall(r"法则：([^（\n。；]+)", text):
            name = m.strip()
            if name and name not in title_set and name not in ("标题",):
                problems.append("unknown_title:" + name)
        if problems:
            fails.append((row["id"], problems))
    print("FAILS", fails)
    return 0 if sha == EXPECTED_SHA and not missing and not fails else 1


if __name__ == "__main__":
    sys.exit(main())
