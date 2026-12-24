#!/usr/bin/env python3
"""Scan AIoT English prose for AI tells / first-person / defensive hedges
and verify fact/citation/equation invariants across rewrites.

Usage:
    python check_polish.py scan <file> [--lines START-END] [--format md|text]
    python check_polish.py diffcheck <before> <after> [--format md|text]

Zero third-party dependencies (Python 3.9+ standard library only).
"""

from __future__ import annotations

import argparse
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

# ---------------------------------------------------------------------------
# Scan patterns (candidates to judge in context)
# ---------------------------------------------------------------------------

PATTERNS: list[tuple[str, str, str, str, int]] = [
    ("R1", "First-person pronoun",
     r"\b(?:[Ww]e|[Oo]ur(?:s|selves)?|[Uu]s|[Mm]y|[Mm]ine)\b"
     r"|(?<!Section\s)(?<!Table\s)(?<!Part\s)(?<!Type\s)(?<!Phase\s)(?<!Stage\s)(?<!Tier\s)(?<!Class\s)(?<!Model\s)(?<!Case\s)(?<!\()\bI\b(?!\.\s)(?!\))",
     "Rule 1: replace with objective third-person active or passive voice",
     0),
    ("A1", "AI vocabulary",
     r"\b(delv(?:e|es|ed|ing)|underscor(?:e|es|ed|ing)|showcas(?:e|es|ed|ing)|pivotal"
     r"|intricate|tapestry|testament|realm|landscape|seamless(?:ly)?|foster(?:s|ed|ing)?"
     r"|harness(?:es|ed|ing)?|unlock(?:s|ed|ing)?|unveil(?:s|ed|ing)?|multifaceted"
     r"|holistic|cutting-edge|synergy|paradigm shift|meticulous(?:ly)?|plug-and-play"
     r"|auditable|pathway)\b",
     "Replace with plain engineering verb or concrete technical noun",
     re.IGNORECASE),
    ("A2", "Boilerplate emphasis",
     r"\b(it is worth (?:noting|mentioning)|it should be noted|it is important to note"
     r"|notably,|importantly,|interestingly,|crucially,|needless to say)\b",
     "Delete filler emphasis; let factual content carry weight",
     re.IGNORECASE),
    ("A3", "Significance hype",
     r"\b(paves? the way|opens? (?:up )?new avenues|sheds? light on|bridges? the gap"
     r"|of paramount importance|plays? an? (?:vital|crucial|key|critical) role"
     r"|lays? a solid foundation|has the potential to revolutioni[sz]e)\b",
     "State the concrete engineering consequence or delete",
     re.IGNORECASE),
    ("A4", "Empty intensifier",
     r"\b(significantly|substantially|dramatically|remarkably|considerably|greatly"
     r"|(?:extensive|comprehensive|thorough) experiments|a wide range of"
     r"|superior performance|excellent results)\b",
     "Replace with source number + comparator, or drop ('significantly' needs a statistical test)",
     re.IGNORECASE),
    ("A5", "Stiff verb / nominalization",
     r"\b(utiliz(?:e|es|ed|ing)|facilitat(?:e|es|ed|ing)|in order to|prior to|subsequently"
     r"|perform(?:s|ed|ing)? an? (?:analysis|evaluation|comparison|investigation)"
     r"|conduct(?:s|ed|ing)? an? (?:analysis|investigation|study) (?:of|into)"
     r"|achiev(?:e|es|ed|ing) an? improvement|executes? a [a-z-]+ (?:data-driven )?pipeline)\b",
     "Use plain direct verb ('use', 'allow', 'to', 'before', 'then', 'analyze', 'operates in N steps')",
     re.IGNORECASE),
    ("A6", "Copula avoidance",
     r"\b(serves? as|stands? as|acts? as|boasts?)\b",
     "Use 'is' or 'has' unless denoting a genuine technical role",
     re.IGNORECASE),
    ("A7", "Cliché opener",
     r"\b(in recent years|with the rapid (?:development|growth|advancement)"
     r"|in today's world|in the era of|has emerged as a promising"
     r"|has attracted (?:increasing|growing|widespread) attention)\b",
     "Replace with concrete domain need (Broad-to-Specific Funnel)",
     re.IGNORECASE),
    ("A8", "Unbacked priority / novelty",
     r"\b(to (?:the best of )?(?:our|current) knowledge|for the first time"
     r"|the first (?:study|work|method|paper|approach|framework|model|system) to"
     r"|a novel (?:method|approach|framework|model|system|algorithm))\b",
     "State exact technical distinction relative to close prior work",
     re.IGNORECASE),
    ("A9", "Potential over-claiming verb",
     r"\b(proves?|proved|demonstrat(?:e|es|ed|ing) that|confirm(?:s|ed|ing) that"
     r"|validat(?:e|es|ed|ing) that|establish(?:es|ed|ing) that|guarantees?|universally)\b",
     "Verify evidence strength; use 'shows' / 'indicates' / 'is associated with' unless controlled test supports it",
     re.IGNORECASE),
    ("B1", "Superficial -ing tail",
     r",\s*(?:thereby\s+)?(?:highlight|underscor|demonstrat|showcas|reflect|emphasi[sz]"
     r"|ensur|leav|reveal)(?:ing)\b",
     "Cut unearned tail or recast as an evidence-backed follow-up sentence",
     re.IGNORECASE),
    ("B2", "Figure-reference filler",
     r"\b(as can be seen from|it can be (?:seen|observed|noted) that"
     r"|as (?:is )?shown in [^,.;]{1,18},? it can be)\b",
     "Lead with the finding and place (Fig. X) in parentheses",
     re.IGNORECASE),
    ("B3", "Em-dash",
     r"\u2014|(?<!-)---(?!-)",
     "Replace with commas, parentheses, or separate sentences",
     0),
    ("B4", "Stiff LLM phrasing",
     r"\benables?\b|,\s+yet\s+|\bconsequently,\s+",
     "Prefer 'allows / supports', ', but ', or 'However, / As a result,'",
     re.IGNORECASE),
    ("D1", "Defensive hedging / apology",
     r"\b(?:may|might|could)\s+(?:potentially|possibly|perhaps|arguably)\b"
     r"|\b(?:to some extent|somewhat|admittedly|while not without limitations)\b"
     r"|\b(?:although|though|while) further (?:research|work|study) is needed\b"
     r"|\bthis is not to say\b|\bit should be noted that this does not imply\b",
     "Remove defensive padding; keep only real uncertainty matched to evidence, stated once",
     re.IGNORECASE),
]

CONNECTIVES = (
    "moreover", "furthermore", "additionally", "in addition", "also",
    "in particular", "consequently", "therefore", "thus", "however",
    "nevertheless", "nonetheless", "notably", "importantly", "overall",
)

TEX_SKIP_BEGIN = re.compile(
    r"\\begin\{(equation|align|gather|multline|eqnarray|array|matrix|tabular|table"
    r"|figure|lstlisting|verbatim|tikzpicture|algorithm|algorithmic)\*?\}"
)
TEX_SKIP_END = re.compile(
    r"\\end\{(equation|align|gather|multline|eqnarray|array|matrix|tabular|table"
    r"|figure|lstlisting|verbatim|tikzpicture|algorithm|algorithmic)\*?\}"
)


def strip_tex_prose(line: str) -> str:
    """Strip TeX comments, math, cite/ref commands, and command tokens for prose scanning."""
    line = re.sub(r"(?<!\\)%.*$", "", line)
    line = re.sub(r"\$\$[\s\S]*?\$\$", " ", line)
    line = re.sub(r"(?<!\\)\$[^$\n]*\$", " ", line)
    line = re.sub(r"\\\[[^\]]*\\\]|\\\([^)]*\\\)", " ", line)
    line = re.sub(
        r"\\(?:cite[a-zA-Z]*|ref|eqref|label|autoref|url|bibliography"
        r"|includegraphics|input|include)\s*(?:\[[^\]]*\])?\{[^}]*\}",
        " ",
        line,
    )
    line = re.sub(r"\\[a-zA-Z@]+\*?", " ", line)
    return line


def split_sentences(text: str) -> list[str]:
    protected = re.sub(
        r"\b(Fig|Table|Sec|Eq|et al|vs|e\.g|i\.e|No|Vol|approx|Dr|Prof)\.",
        r"\1<DOT>",
        text,
        flags=re.IGNORECASE,
    )
    protected = re.sub(r"(\d)\.(\d)", r"\1<DOT>\2", protected)
    protected = re.sub(r"\s+", " ", protected).strip()
    if not protected:
        return []
    raw = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9(\[\"])", protected)
    return [s.replace("<DOT>", ".").strip() for s in raw if s.strip()]


def word_count(sentence: str) -> int:
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'.-]*", sentence))


def parse_line_range(spec: str | None, total: int) -> tuple[int, int]:
    if not spec:
        return 1, total
    match = re.fullmatch(r"(\d+)\s*-\s*(\d+)", spec.strip())
    if not match:
        sys.exit("--lines expects START-END, e.g., 10-80")
    lo, hi = int(match.group(1)), int(match.group(2))
    return max(1, lo), min(total, hi)


def run_scan(path: Path, line_spec: str | None, fmt: str) -> int:
    if not path.is_file():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 2

    raw_lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    lo, hi = parse_line_range(line_spec, len(raw_lines))
    is_tex = path.suffix.lower() in {".tex", ".sty", ".cls"}
    is_md = path.suffix.lower() in {".md", ".markdown"}
    compiled = [(c, cat, re.compile(rx, flags), hint) for c, cat, rx, hint, flags in PATTERNS]

    hits: list[dict] = []
    prose_lines: list[str] = []
    in_skip = False
    in_md_fence = False

    for idx, raw in enumerate(raw_lines, start=1):
        if is_tex:
            if in_skip:
                if TEX_SKIP_END.search(raw):
                    in_skip = False
                continue
            if TEX_SKIP_BEGIN.search(raw):
                in_skip = not bool(TEX_SKIP_END.search(raw))
                continue
            text = strip_tex_prose(raw)
        elif is_md:
            if raw.lstrip().startswith("```"):
                in_md_fence = not in_md_fence
                continue
            if in_md_fence or raw.lstrip().startswith("|"):
                continue
            text = re.sub(r"^\s*>\s*", "", raw)
        else:
            text = raw

        if not (lo <= idx <= hi):
            continue
        stripped = text.strip()
        if not stripped or stripped.startswith("#"):
            continue
        prose_lines.append(stripped)

        for code, cat, rx, hint in compiled:
            for m in rx.finditer(stripped):
                frag = m.group(0).strip()
                if not frag:
                    continue
                s0 = max(0, m.start() - 24)
                s1 = min(len(stripped), m.end() + 24)
                hits.append({
                    "line": idx,
                    "code": code,
                    "cat": cat,
                    "match": frag,
                    "context": stripped[s0:s1].strip(),
                    "hint": hint,
                })

    sentences = split_sentences(" ".join(prose_lines))
    lengths = [word_count(s) for s in sentences if word_count(s) >= 3]
    n_sent = len(lengths)
    mean_len = round(statistics.mean(lengths), 1) if lengths else 0.0
    cv = round(statistics.pstdev(lengths) / mean_len, 2) if n_sent > 1 and mean_len else 0.0
    short_pct = round(100.0 * sum(1 for x in lengths if x <= 12) / n_sent, 1) if n_sent else 0.0
    med_pct = round(100.0 * sum(1 for x in lengths if 13 <= x <= 24) / n_sent, 1) if n_sent else 0.0
    long_pct = round(100.0 * sum(1 for x in lengths if x >= 25) / n_sent, 1) if n_sent else 0.0
    over_30 = [(s, word_count(s)) for s in sentences if word_count(s) > 30]

    conn_runs: list[int] = []
    cur = 0
    conn_count = 0
    for s in sentences:
        head = s.lstrip("\"'([").lower()
        if any(head.startswith(c + " ") or head.startswith(c + ",") for c in CONNECTIVES):
            conn_count += 1
            cur += 1
        else:
            if cur >= 2:
                conn_runs.append(cur)
            cur = 0
    if cur >= 2:
        conn_runs.append(cur)
    conn_rate = round(conn_count / n_sent, 2) if n_sent else 0.0

    if fmt == "md":
        out = [
            f"# Polish Scan Report: `{path.name}`",
            "",
            f"* Candidate hits: **{len(hits)}**",
            f"* Sentences: **{n_sent}** | Mean: **{mean_len} words** | CV: **{cv}** (target >= 0.35)",
            f"* Length split: short (<=12w) **{short_pct}%**, medium (13-24w) **{med_pct}%**, long (>=25w) **{long_pct}%**",
            f"* Sentence-initial connective rate: **{conn_rate}**"
            + (f" | Consecutive runs (>=2): **{conn_runs}**" if conn_runs else " | Consecutive runs: **none**"),
            "",
        ]
        if hits:
            out += ["## Candidate Hits", "", "| Line | Code | Category | Match | Context | Hint |", "| --- | --- | --- | --- | --- | --- |"]
            for h in sorted(hits, key=lambda x: (x["line"], x["code"])):
                ctx = h["context"].replace("|", "/")
                out.append(f"| {h['line']} | {h['code']} | {h['cat']} | `{h['match']}` | {ctx} | {h['hint']} |")
            out.append("")
        if over_30:
            out += ["## Sentences Over 30 Words", ""]
            for s, n in over_30[:20]:
                trunc = s if len(s) <= 110 else s[:109] + "..."
                out.append(f"* ({n}w) {trunc}")
            out.append("")
        out.append("Note: All hits are candidates to verify in context (keep 'significantly' with a reported test and legitimate hedges for real uncertainty).")
        print("\n".join(out))
    else:
        print(f"scan: {path.name} | hits={len(hits)} | sent={n_sent} mean={mean_len}w cv={cv} S={short_pct}% M={med_pct}% L={long_pct}% conn_rate={conn_rate} runs={conn_runs}")
        for h in sorted(hits, key=lambda x: (x["line"], x["code"])):
            print(f"  L{h['line']:<4} [{h['code']}] {h['cat']}: {h['match']!r} | {h['context']}")
        for s, n in over_30[:20]:
            trunc = s if len(s) <= 100 else s[:99] + "..."
            print(f"  LONG ({n}w): {trunc}")
    return 0


# ---------------------------------------------------------------------------
# Diffcheck (strict invariant verification across rewrites)
# ---------------------------------------------------------------------------

_COMMENT = re.compile(r"(?m)(?<!\\)%.*$")
_ALPHA_UNITS = (
    r"ms|us|ns|ps|s|min|hr|hrs|h|days?|months?|years?"
    r"|GHz|MHz|kHz|Hz|Gbps|Mbps|kbps|bps"
    r"|km|cm|mm|um|nm|m|dBm|dBi|dBc|dB"
    r"|kWh|mWh|Wh|kW|mW|uW|W|mJ|uJ|J|mAh|Ah|mA|uA|A|kV|mV|V"
    r"|Lux|lux|TB|GB|MB|kB|KB|B|fps|ppm|ppb|rad|deg"
)
_NUM = re.compile(
    rf"(?<!\w)(-?\d+(?:,\d{{3}})*(?:\.\d+)?(?:/\d+)?"
    rf"(?:(?:\s*(?:\\?%|°C|°F|°|\u2103))|(?:\s*(?:{_ALPHA_UNITS})\b))?)"
)
_TEX_KEY = re.compile(r"\\(?:cite[a-zA-Z]*|ref|eqref|label|autoref)\s*(?:\[[^\]]*\])?\{([^}]*)\}")
_IEEE_CITE = re.compile(r"\[(\d+(?:\s*[-,]\s*\d+)*)\]")
_MATH_INLINE = re.compile(r"(?<!\\)\$[^$\n]+?\$")
_MATH_DISPLAY = re.compile(r"\$\$[\s\S]+?\$\$|\\\[[\s\S]+?\\\]")
_MATH_ENV = re.compile(r"\\begin\{(equation|align|gather|multline)\*?\}[\s\S]*?\\end\{\1\*?\}")


def _extract_invariants(text: str, is_tex: bool = False) -> tuple[Counter[str], Counter[str], Counter[str]]:
    clean = _COMMENT.sub("", text) if is_tex else text
    nums = Counter(re.sub(r"\s+", " ", m.replace("\\%", "%").strip()) for m in _NUM.findall(clean))

    keys: Counter[str] = Counter()
    for group in _TEX_KEY.findall(clean):
        for k in group.split(","):
            if k.strip():
                keys[f"tex:{k.strip()}"] += 1
    for group in _IEEE_CITE.findall(clean):
        keys[f"cite:[{re.sub(r'\s+', '', group)}]"] += 1

    eqs: Counter[str] = Counter()
    for rx in (_MATH_ENV, _MATH_DISPLAY, _MATH_INLINE):
        for m in rx.finditer(clean):
            eqs[re.sub(r"\s+", " ", m.group(0).strip())] += 1
    return nums, keys, eqs


def run_diffcheck(before_path: Path, after_path: Path, fmt: str) -> int:
    for p in (before_path, after_path):
        if not p.is_file():
            print(f"Error: file not found: {p}", file=sys.stderr)
            return 2

    nb, kb, eb = _extract_invariants(
        before_path.read_text(encoding="utf-8", errors="replace"),
        is_tex=before_path.suffix.lower() in {".tex", ".sty", ".cls"},
    )
    na, ka, ea = _extract_invariants(
        after_path.read_text(encoding="utf-8", errors="replace"),
        is_tex=after_path.suffix.lower() in {".tex", ".sty", ".cls"},
    )

    issues: list[tuple[str, str, str, int, int]] = []
    for cat, cb, ca in (("number/unit", nb, na), ("citation/ref", kb, ka), ("equation", eb, ea)):
        for item in sorted(set(cb) | set(ca)):
            if cb[item] != ca[item]:
                status = "REMOVED" if ca[item] < cb[item] else "ADDED"
                issues.append((status, cat, item, cb[item], ca[item]))

    if fmt == "md":
        out = [f"# Invariant Diffcheck: `{before_path.name}` -> `{after_path.name}`", ""]
        if not issues:
            out.append("[OK] All protected numbers/units, citation/reference keys, and equations are unchanged.")
        else:
            out += ["| Status | Category | Item | Before -> After |", "| --- | --- | --- | --- |"]
            for st, cat, item, b_cnt, a_cnt in issues:
                safe_item = item[:72].replace("|", "/")
                out.append(f"| [{st}] | {cat} | `{safe_item}` | {b_cnt} -> {a_cnt} |")
            out.append("")
            out.append("[WARNING] Protected invariant mismatch detected. Verify every change against source evidence.")
        print("\n".join(out))
    else:
        print(f"diffcheck: {before_path.name} -> {after_path.name}")
        if not issues:
            print("  [OK] All protected numbers/units, citation/reference keys, and equations are unchanged.")
        else:
            for st, cat, item, b_cnt, a_cnt in issues:
                print(f"  [{st}] {cat}: {item!r} ({b_cnt} -> {a_cnt})")
            print("  [WARNING] Protected invariant mismatch detected.")
    return 1 if issues else 0


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    ap = argparse.ArgumentParser(description="AIoT paper polishing scanner and invariant diffchecker.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sp_scan = sub.add_parser("scan", help="Scan prose for AI tells, first-person pronouns, and rhythm stats.")
    sp_scan.add_argument("file", type=Path)
    sp_scan.add_argument("--lines", default=None, help="Optional START-END line range")
    sp_scan.add_argument("--format", choices=["md", "text"], default="md")

    sp_diff = sub.add_parser("diffcheck", help="Check that numbers, citations, and equations were not altered.")
    sp_diff.add_argument("before", type=Path)
    sp_diff.add_argument("after", type=Path)
    sp_diff.add_argument("--format", choices=["md", "text"], default="md")

    args = ap.parse_args()
    if args.cmd == "scan":
        return run_scan(args.file, args.lines, args.format)
    return run_diffcheck(args.before, args.after, args.format)


if __name__ == "__main__":
    raise SystemExit(main())
