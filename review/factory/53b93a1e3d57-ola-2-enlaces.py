"""Enlaces Markdown relativos rotos, o a archivos sin versionar, en los .md de uso actual y de review/."""
import os, pathlib, re, subprocess, sys


def versionados(root):
    """Archivos versionados y sus carpetas, relativos a root. Si git falla, corta: sin ese dato no hay veredicto."""
    salida = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True, check=True).stdout
    archivos = set(salida.decode("utf-8").split("\0")) - {""}
    return archivos | {p.as_posix() for a in archivos for p in pathlib.PurePosixPath(a).parents}


def revisar(root, en_git):
    """Devuelve (archivos leídos, enlaces relativos, problemas)."""
    files = [root / n for n in ("README.md", "README.es.md", "MAPA.md", "AGENTS.md", "PLAN_2026-08-22.md", "codigo/README.md")]
    files += sorted((root / "divulgacion").rglob("*.md"))
    files += sorted((root / "docs").rglob("*.md")) + sorted((root / "review").rglob("*.md"))
    total, problemas = 0, []
    for f in files:
        origen = f.relative_to(root).as_posix()
        for m in re.finditer(r"\]\(<?([^)\s>]+)", f.read_text(encoding="utf-8", errors="replace")):
            target = m.group(1).split("#")[0]
            if not target or re.match(r"[a-z]+:", target):
                continue
            total += 1
            destino = pathlib.PurePath(os.path.relpath(f.parent / target, root)).as_posix()
            if not (f.parent / target).exists():
                problemas.append(f"ROTO {origen} -> {target}")
            elif origen in en_git and destino not in en_git:
                problemas.append(f"SIN VERSIONAR {origen} -> {target}")
    return len(files), total, problemas


if __name__ == "__main__":
    raiz = pathlib.Path(sys.argv[1]).resolve()
    archivos, enlaces, problemas = revisar(raiz, versionados(raiz))
    print(*problemas, sep="\n", end="\n" if problemas else "")
    print(f"archivos={archivos} enlaces={enlaces} problemas={len(problemas)}")
    sys.exit(1 if problemas else 0)
