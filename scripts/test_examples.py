#!/usr/bin/env python3
"""Compile chaque exemple malgache (CV et lettre) et vérifie une page de texte."""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENGINE = sys.argv[1] if len(sys.argv) > 1 else "pdflatex"


def main():
    failed = []
    for source in sorted((ROOT / "examples" / "madagascar").glob("*/*")):
        label = f"{source.parent.name}-{source.name}"
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "repo"
            shutil.copytree(ROOT, folder, ignore=shutil.ignore_patterns(
                ".git", "mon-cv", "build"))
            shutil.copytree(source, folder / "mon-cv")
            (folder / "mon-cv" / "settings.tex").write_text(
                f"\\def\\cvmylang{{{source.name}}}\n"
                "\\def\\cvmytheme{early-career}\n", encoding="utf-8")
            (folder / "build").mkdir()
            data = (source / "cv-content.tex").read_text(encoding="utf-8")
            name = re.search(r"\\cvname\{([^}]*)\}", data).group(1)
            for job in ("main", "letter"):
                done = subprocess.run(
                    [ENGINE, "-interaction=nonstopmode", "-halt-on-error",
                     "-output-directory=build", f"{job}.tex"],
                    cwd=folder, capture_output=True)
                if done.returncode:
                    failed.append(f"{label} {job} : compilation")
                    continue
                text = subprocess.run(
                    ["pdftotext", "-enc", "UTF-8", f"build/{job}.pdf", "-"],
                    cwd=folder, check=True, capture_output=True,
                    encoding="utf-8").stdout
                if name not in text or text.count("\f") != 1:
                    failed.append(f"{label} {job} : nom absent ou plus d'une page")
    if failed:
        sys.exit("ECHEC exemples : " + " ; ".join(failed))
    print("OK    exemples malgaches")


if __name__ == "__main__":
    main()
