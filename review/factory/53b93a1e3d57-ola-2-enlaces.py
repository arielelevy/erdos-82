"""Enlaces Markdown relativos rotos en los .md de uso actual y de review/."""
import re, sys, pathlib

root = pathlib.Path(sys.argv[1])
files = [root / n for n in ("README.md", "MAPA.md", "AGENTS.md")]
files += sorted((root / "docs").rglob("*.md")) + sorted((root / "review").rglob("*.md"))
total = bad = 0
for f in files:
    for m in re.finditer(r"\]\(<?([^)\s>]+)", f.read_text(encoding="utf-8", errors="replace")):
        target = m.group(1).split("#")[0]
        if not target or re.match(r"[a-z]+:", target):
            continue
        total += 1
        if not (f.parent / target).exists():
            bad += 1
            print("ROTO", f.relative_to(root).as_posix(), "->", target)
print(f"archivos={len(files)} enlaces={total} rotos={bad}")
sys.exit(1 if bad else 0)
