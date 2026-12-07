#!/usr/bin/env python3
"""Score faze600 3.1 fixtures: titles, index, voice, and whether this turn delivers."""
import hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_SHA = "7dcaa1a98141bdee2a44cbd6df1e51ed0619d20e22e8779ed5586a0c1c204eed"
BOOKS = ["life.md", "work.md", "management.md", "parenting.md", "wealth.md", "break.md"]
CLICHES = ["综上所述", "值得注意的是", "希望这对你有帮助", "作为一个AI", "首先", "其次"]
SECTION = re.compile(r"(^|\n)\s*[一二三四]、")


def cjk_len(text):
    return sum(1 for ch in text if "\u4e00" <= ch <= "\u9fff")


def lines(text):
    return [ln.strip() for ln in text.splitlines() if ln.strip()]


def edge(line):
    return line.replace("*", "").strip()


def titles_from_refs():
    got = []
    for name in BOOKS:
        for line in (ROOT / "faze600/references" / name).read_text(encoding="utf-8").splitlines():
            m = re.match(r"^(\d+)\s+(.+)$", line)
            if m:
                got.append(m.group(2))
    return got


def question_titles(text):
    found = []
    for line in text.splitlines():
        if line.startswith("- 对用户候选："):
            parts = line.split("：", 1)[1]
            for chunk in parts.split("；"):
                chunk = chunk.strip()
                if chunk.startswith("法则："):
                    title = chunk[len("法则："):].replace("（要打破）", "")
                    found.append(title)
    return found


def impact(text):
    insight = ("其实" in text) or ("不是" in text) or ("误读" in text)
    healing = ("你可以不" in text) or ("换谁" in text)
    value = any(w in text for w in ("今天", "今晚", "分钟", "周三", "周四", "九点"))
    return insight, healing, value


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
    print("INDEX_TITLES", len(q_titles), "MISSING", len(missing))
    answer_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "tests/answers.json"
    answers = json.loads(answer_path.read_text(encoding="utf-8"))
    print("ANSWERS", answer_path.name)
    fails = []
    for row in answers:
        text = row["answer"]
        kind = row["kind"]
        problems = []
        body_lines = lines(text)
        first = edge(body_lines[0]) if body_lines else ""
        last = edge(body_lines[-1]) if body_lines else ""
        n = cjk_len(text)
        ins, heal, val = impact(text)
        print(f"IMPACT {row['id']} cjk={n} insight={int(ins)} healing={int(heal)} value={int(val)}")
        if SECTION.search(text) or "\n#" in text or text.startswith("#"):
            problems.append("headings")
        if kind == "simple":
            if not 150 <= n <= 350:
                problems.append(f"cjk={n}")
            if "误读" not in text and "不是" not in text:
                problems.append("no_reframe")
            if "今天" not in text and "今晚" not in text:
                problems.append("no_today")
        if kind == "ambiguous":
            if text.count("？") != 1:
                problems.append(f"questions={text.count('？')}")
            if text.count("如果") < 2:
                problems.append("no_branches")
            if "如果" in text and "？" in text and text.find("如果") > text.find("？"):
                problems.append("question_first")
            if "今天" not in text and "分钟" not in text:
                problems.append("no_action")
            if "核心结论" in text:
                problems.append("heavy")
        if kind in ("emotion", "postmortem", "decision"):
            if not 400 <= n <= 800:
                problems.append(f"cjk={n}")
            if first.startswith("结论") or first.startswith("核心"):
                problems.append("no_banghe")
            if "其实" not in text:
                problems.append("no_payoff")
            if "你可以不" not in text:
                problems.append("no_permission")
            if not any(w in text for w in ("今天", "今晚", "分钟")):
                problems.append("no_action")
            if len(last) > 20 or len(last) < 4:
                problems.append(f"jinju={len(last)}")
        if kind == "postmortem" and "下次" not in text:
            problems.append("no_next")
        if kind == "kaowen":
            if text.count("？") != 3:
                problems.append(f"questions={text.count('？')}")
            opening = []
            for ln in body_lines:
                if "？" in ln or "?" in ln:
                    break
                opening.append(ln)
            if cjk_len("".join(opening)) < 8:
                problems.append("no_opening")
            if "建议卡" in text or "你可以不" in text:
                problems.append("concluded")
            if "三十" not in text and "30" not in text:
                problems.append("no_window")
        if kind == "business":
            if not 500 <= n <= 1000:
                problems.append(f"cjk={n}")
            if "采纳" not in text or "降级" not in text:
                problems.append("no_tradeoff")
            if "建议卡" not in text:
                problems.append("no_card")
            if not re.search(r"\d", text):
                problems.append("no_number")
            if first.startswith("结论") or first.startswith("核心"):
                problems.append("no_banghe")
            if len(last) > 20:
                problems.append(f"jinju={len(last)}")
        if kind == "words":
            if "「" not in text:
                problems.append("no_line")
            if "建议卡" not in text:
                problems.append("no_card")
            if len(last) > 20:
                problems.append(f"jinju={len(last)}")
            if not any(w in text for w in ("今天", "今晚", "周三", "周四")):
                problems.append("no_when")
        if kind == "pushback" and "改" not in text:
            problems.append("no_update")
        if kind == "resume" and "建议卡" not in text:
            problems.append("no_card")
        if kind not in ("kaowen",) and not val and kind in ("simple", "ambiguous", "emotion", "postmortem", "decision", "business", "words"):
            problems.append("no_value_this_turn")
        for c in CLICHES:
            if c in text:
                problems.append("cliche:" + c)
        if "《" in text and kind != "source":
            problems.append("book_citation")
        for m in re.findall(r"法则：([^（\n。；]+)", text):
            name = m.strip().strip("」")
            if name and name not in title_set and name not in ("标题",):
                problems.append("unknown_title:" + name)
        if problems:
            fails.append((row["id"], problems))
    print("FAILS", fails)
    return 0 if sha == EXPECTED_SHA and not missing and not fails else 1


if __name__ == "__main__":
    sys.exit(main())
