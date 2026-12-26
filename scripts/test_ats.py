#!/usr/bin/env python3
"""Vérifie le texte extrait des PDF d'exemple avec pdftotext.

Contrôles : identité présente, accents intacts, aucune ligature ni caractère
perdu, titres de sections tous présents et dans l'ordre déclaré par le thème,
une seule page pour le thème compact.

Ce test porte sur l'extraction du texte. Il ne garantit pas qu'un ATS donné
acceptera le CV.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("fr", "en")
TITLES = {  # clé : (français, anglais)
    "summary": ("Profil", "Summary"),
    "experience": ("Expérience", "Experience"),
    "education": ("Formation", "Education"),
    "skills": ("Compétences", "Skills"),
    "projects": ("Projets", "Projects"),
    "languages": ("Langues", "Languages"),
    "certifications": ("Certifications", "Certifications"),
    "research": ("Intérêts de recherche", "Research Interests"),
    "publications": ("Publications", "Publications"),
}
ACCENTED = {"fr": ("Étudiant", "mathématiques"), "en": ()}


def read(path):
    return path.read_text(encoding="utf-8")


def section_order(theme):
    """Ordre déclaré par le thème, sinon ordre par défaut de la classe."""
    style = read(ROOT / "themes" / theme / f"theme-{theme}.sty")
    found = re.search(r"\\cvorder\{([^}]*)\}", style)
    if not found:
        macros = read(ROOT / "common" / "atscv-macros.sty")
        found = re.search(r"\\ats@order\{([^}]*)\}", macros)
    return re.sub(r"[%\s]", "", found.group(1)).split(",")


def check(theme, lang):
    pdf = ROOT / "build" / f"{theme}-{lang}.pdf"
    if not pdf.exists():
        return [f"PDF absent : {pdf.name} (lancez make themes)"]
    text = subprocess.run(
        ["pdftotext", "-enc", "UTF-8", str(pdf), "-"],
        check=True, capture_output=True, encoding="utf-8").stdout
    errors = []

    folder = "bilingual" if theme == "bilingual" else lang
    data = read(ROOT / "examples" / folder / "cv-content.tex")
    for command in ("cvname", "cvemail", "cvphone"):
        value = re.search(rf"\\{command}\{{([^}}]*)\}}", data).group(1)
        if value not in text:
            errors.append(f"valeur introuvable : {value}")

    for word in ACCENTED[lang]:
        if word not in text:
            errors.append(f"accents mal extraits : {word}")
    bad = sorted({c for c in text if "\ufb00" <= c <= "\ufb06" or c == "\ufffd"})
    if bad:
        errors.append("caractères interdits : " + ", ".join(map(repr, bad)))

    present = set(re.findall(r"\\cvblock\{(\w+)\}", data))
    index = LANGS.index(lang)
    expected = [TITLES[k][index] for k in section_order(theme) if k in present]
    lines = [line.strip() for line in text.splitlines()]
    found = [line for line in lines if line in expected]
    if len(expected) != len(present):
        errors.append("un bloc du contenu manque dans l'ordre du thème")
    if found != expected:
        errors.append(f"sections attendues {expected}, lues {found}")

    if theme == "compact" and text.count("\f") > 1:
        errors.append("le thème compact dépasse une page")
    return errors


def check_letter(theme, lang):
    pdf = ROOT / "build" / f"{theme}-{lang}-letter.pdf"
    if not pdf.exists():
        return [f"PDF absent : {pdf.name} (lancez make letters)"]
    text = subprocess.run(
        ["pdftotext", "-enc", "UTF-8", str(pdf), "-"],
        check=True, capture_output=True, encoding="utf-8").stdout
    errors = []
    name = "Camille Exemple"
    subject, opening = {"fr": ("Objet", "Madame, Monsieur,"),
                        "en": ("Subject", "Dear Hiring Manager,")}[lang]
    positions = [text.find(name), text.find(subject), text.find(opening),
                 text.rfind(name)]
    if -1 in positions or positions != sorted(set(positions)):
        errors.append("ordre de lecture : en-tête, objet, appel, signature")
    if any("\ufb00" <= c <= "\ufb06" or c == "\ufffd" for c in text):
        errors.append("ligature ou caractère perdu")
    if text.count("\f") > 1:
        errors.append("la lettre d'exemple dépasse une page")
    return errors


def main():
    themes = sorted(p.name for p in (ROOT / "themes").iterdir() if p.is_dir())
    failed = total = 0
    for theme in themes:
        for lang in LANGS:
            for suffix, checker in (("", check), ("-letter", check_letter)):
                errors = checker(theme, lang)
                print(f"{'ECHEC' if errors else 'OK   '} {theme}-{lang}{suffix}")
                for error in errors:
                    print(f"      - {error}")
                failed += bool(errors)
                total += 1
    print(f"\n{total - failed}/{total} PDF conformes")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
