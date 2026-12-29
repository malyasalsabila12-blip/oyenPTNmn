#!/usr/bin/env python3
"""Automated integrity validator for TEST_CASE_OYEN_TEMBUS_PTN.md."""
import re
import sys
import urllib.parse
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

REPO = Path(__file__).resolve().parent.parent
MASTER = REPO / "TEST_CASE_OYEN_TEMBUS_PTN.md"


def gfm_slug(heading_text: str) -> str:
    s = heading_text.strip().lower()
    s = re.sub(r"[*`]", "", s)
    s = re.sub(r"[^\w\s-]", "", s, flags=re.UNICODE)
    return s.replace(" ", "-")


def main() -> int:
    txt = MASTER.read_text(encoding="utf-8")
    errors = []

    # 1. Verify unique ### TC-... detail blocks & parse status
    tc_matches = list(re.finditer(r"^###\s+(TC-[A-Z0-9-]+)\s+\u2014\s+(.+)$", txt, re.M))
    tc_ids = [m.group(1) for m in tc_matches]
    dups = [k for k, v in Counter(tc_ids).items() if v > 1]
    if dups:
        errors.append(f"Duplicate TC detail blocks: {dups}")

    detail_status = {}
    mod_status = {}
    for i, m in enumerate(tc_matches):
        tc = m.group(1)
        end = tc_matches[i + 1].start() if i + 1 < len(tc_matches) else len(txt)
        blk = txt[m.end():end]
        sm = re.search(r"\|\s*\*\*Status\*\*\s*\|\s*`?([^|`\n]+)`?\s*\|", blk)
        st = sm.group(1).strip() if sm else "MISSING"
        if st == "MISSING":
            errors.append(f"{tc}: Missing Status row in detail table")
        detail_status[tc] = st

        if tc.startswith(("TC-LOG", "TC-SGN", "TC-ONB")):
            mod = "Onboarding"
        elif tc.startswith("TC-EXC"):
            mod = "Exercise"
        elif tc.startswith("TC-PRM"):
            mod = "Premium"
        else:
            num = int(tc.split("-")[1])
            mod = "Homepage" if (num <= 52 or num in (151, 152)) else ("Insight" if (num <= 122 or num == 153) else "Lainnya")
        mod_status.setdefault(mod, Counter())[st] += 1

    # 2. Verify every TC row in summary matrices matches detail block status
    matrix_seen = set()
    for m in re.finditer(r"^\|\s*`(TC-(?:[A-Z]+-)?\d+)`\s*\|(.+)$", txt, re.M):
        tc = m.group(1)
        if tc in matrix_seen:
            continue
        matrix_seen.add(tc)
        cols = [c.strip().strip("`") for c in m.group(2).split("|") if c.strip() != ""]
        # Find status token among columns
        valid_statuses = {"Pass", "Fail", "Partial", "Evidence Attached", "In Progress", "Not Executed", "Not Run", "Blocked"}
        mst = next((c for c in cols if c in valid_statuses), None)
        if tc in detail_status and mst and detail_status[tc] != mst:
            errors.append(f"Matrix vs Detail status mismatch on {tc}: matrix={mst}, detail={detail_status[tc]}")

    # 3. Verify all internal #anchor links resolve to valid GFM heading slugs
    slug_counts = Counter()
    valid_slugs = set()
    for m in re.finditer(r"^#{1,6}\s+(.+)$", txt, re.M):
        base = gfm_slug(m.group(1))
        if slug_counts[base] == 0:
            valid_slugs.add(base)
        else:
            valid_slugs.add(f"{base}-{slug_counts[base]}")
        slug_counts[base] += 1

    anchor_total = 0
    for m in re.finditer(r"\[([^\]]+)\]\(#([^)]+)\)", txt):
        anchor_total += 1
        anc = m.group(2)
        if anc not in valid_slugs:
            ln = txt[:m.start()].count("\n") + 1
            errors.append(f"Broken internal anchor at L{ln}: #{anc}")

    # 4. Verify all ./evidence/... links exist on disk
    ev_total = 0
    for m in re.finditer(r"\[([^\]]+)\]\((\./evidence/[^)]+)\)", txt):
        ev_total += 1
        decoded = urllib.parse.unquote(m.group(2)[2:])
        if not (REPO / decoded).exists():
            ln = txt[:m.start()].count("\n") + 1
            errors.append(f"Broken evidence link at L{ln}: {m.group(2)}")

    # 5. Verify no stale count strings remain
    for stale in ("10 Pass", "2 Evidence Attached", "14 Evidence Attached", "15 Evidence Attached", "31 Evidence Attached"):
        for m in re.finditer(re.escape(stale), txt):
            ln = txt[:m.start()].count("\n") + 1
            # Ignore substring false positive like '12 Evidence Attached'
            line = txt.splitlines()[ln - 1]
            if stale == "2 Evidence Attached" and "12 Evidence Attached" in line:
                continue
            errors.append(f"Stale count {stale!r} found at L{ln}: {line[:100]}")

    print(f"Total unique TC detail blocks : {len(detail_status)}")
    print(f"Total summary matrix TCs      : {len(matrix_seen)}")
    print(f"Internal #anchors checked     : {anchor_total}")
    print(f"Evidence file links checked   : {ev_total}")
    print("\nBreakdown per module:")
    grand = Counter()
    for mod in ("Onboarding", "Exercise", "Premium", "Homepage", "Insight", "Lainnya"):
        c = mod_status.get(mod, Counter())
        grand.update(c)
        print(f"  {mod:12s} ({sum(c.values()):3d}): {dict(c)}")
    print(f"  {'TOTAL':12s} ({sum(grand.values()):3d}): {dict(grand)}")

    if errors:
        print(f"\nFAILED with {len(errors)} error(s):")
        for e in errors:
            print("  -", e)
        return 1

    print("\nALL VALIDATION CHECKS PASSED!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
