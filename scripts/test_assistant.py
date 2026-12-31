#!/usr/bin/env python3
"""Lance l'assistant avec des réponses fictives dans une copie du dépôt,
compile le CV et la lettre, puis vérifie le texte extrait."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENGINE = sys.argv[1] if len(sys.argv) > 1 else "pdflatex"

ANSWERS = [
    "fr", "fr", "tech",
    "Camille Exemple", "Analyste R&D", "Antananarivo, Madagascar",
    "+261 00 00 000 00", "camille_exemple@example.com",
    "https://www.linkedin.com/in/camille-exemple/", "camille-exemple",
    "Profil avec 100% de caractères spéciaux : # $ { } ~ ^ \\ _",
    "Tuteur", "Association Exemple", "Antananarivo", "2025 -- 2026",
    "[Algèbre] pour 12 élèves", "", "",
    "",                                                    # formation
    "Planificateur", "Python", "2026", "study_planner", "", "",
    "Langages", "C, C#, SQL", "",
    "Français", "courant", "",
    "",                                                    # certifications
    "o",
    "Service RH", "*Entreprise & Fils", "",
    "", "stage en données", "", "Premier paragraphe.", "[Second] à 50%.", "", "",
]


def run(folder):
    subprocess.run([sys.executable, "scripts/assistant.py"], cwd=folder,
                   input="\n".join(ANSWERS) + "\n", encoding="utf-8",
                   check=True, capture_output=True)


def text_of(folder, name):
    done = subprocess.run(
        [ENGINE, "-interaction=nonstopmode", "-halt-on-error",
         "-output-directory=build", f"{name}.tex"],
        cwd=folder, capture_output=True, encoding="utf-8", errors="replace")
    if done.returncode:
        sys.exit(f"ECHEC compilation {name}\n{done.stdout[-2000:]}")
    return subprocess.run(
        ["pdftotext", "-enc", "UTF-8", f"build/{name}.pdf", "-"], cwd=folder,
        check=True, capture_output=True, encoding="utf-8").stdout


def main():
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp) / "repo"
        shutil.copytree(ROOT, folder, ignore=shutil.ignore_patterns(
            ".git", "mon-cv", "build"))
        (folder / "build").mkdir()
        run(folder)
        built = all((folder / "build" / f"{n}.pdf").exists()
                    for n in ("main", "letter"))
        cv = text_of(folder, "main")
        letter = text_of(folder, "letter")
        # Un CV personnel sans lettre ne doit jamais produire la lettre fictive.
        content = folder / "mon-cv" / "letter-content.tex"
        kept = content.read_text(encoding="utf-8")
        content.unlink()
        trapped = subprocess.run(
            [ENGINE, "-interaction=nonstopmode", "-halt-on-error",
             "-output-directory=build", "letter.tex"],
            cwd=folder, capture_output=True).returncode == 0
        content.write_text(kept, encoding="utf-8")
        run(folder)  # second passage : la première version doit être sauvegardée
        saved = list((folder / "mon-cv" / "sauvegardes").glob("*/cv-content.tex"))
    missing = [w for w in ("Camille Exemple", "camille_exemple@example.com",
                           "R&D", "100%", "# $ { }", "C#", "study_planner",
                           "linkedin.com/in/camille-exemple") if w not in cv]
    missing += [w for w in ("*Entreprise & Fils", "stage en données",
                            "à 50%") if w not in letter]
    if cv.find("Compétences") > cv.find("Expérience"):
        missing.append("thème tech non appliqué")
    if not built:
        missing.append("PDF non compilés par l'assistant")
    if trapped:
        missing.append("la lettre fictive a été compilée")
    if not saved:
        missing.append("sauvegarde absente")
    if missing:
        sys.exit(f"ECHEC assistant : {missing}\n{cv}\n{letter}")
    print("OK    assistant")


if __name__ == "__main__":
    main()
