#!/usr/bin/env python3
"""Assistant de création de CV et de lettre / CV and cover letter wizard.

Écrit mon-cv/cv-content.tex, mon-cv/settings.tex et, si demandé,
mon-cv/letter-content.tex. Bibliothèque standard seulement (Linux, Termux).
Les fichiers ne sont écrits qu'à la fin : Ctrl+C ne modifie rien.
"""
import datetime
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "mon-cv"
FILES = ("cv-content.tex", "letter-content.tex", "settings.tex")
MONTHS = ("janvier février mars avril mai juin juillet août septembre "
          "octobre novembre décembre").split()

SPECIAL = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$",
           "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}",
           "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}

UI = "fr"


def tr(fr, en):
    return fr if UI == "fr" else en


def escape(text):
    """Rend un texte libre sans danger pour LaTeX."""
    return "".join(SPECIAL.get(c, c) for c in text)


def unsupported(text):
    """Caractères que pdfLaTeX ne saurait pas composer ici (emoji, etc.)."""
    return sorted({c for c in text
                   if not (32 <= ord(c) < 127 or 160 <= ord(c) < 383
                           or c in "’‘“”–—…€")})


def ask(label, default="", required=False):
    while True:
        hint = f" [{default}]" if default else ""
        value = input(f"{label}{hint} : ")
        value = unicodedata.normalize("NFC", value)
        value = re.sub(r"\s+", " ", value).strip() or default
        bad = unsupported(value)
        if bad:
            print(tr("Caractères non pris en charge : ",
                     "Unsupported characters: ") + " ".join(bad))
        elif required and not value:
            print(tr("Réponse obligatoire.", "An answer is required."))
        else:
            return value


def choose(label, options, default):
    while True:
        value = ask(f"{label} ({'/'.join(options)})", default).lower()
        if value in options:
            return value


def yes(label, default="n"):
    answer = choose(label, [tr("o", "y"), "n"],
                    tr("o", "y") if default == "y" else "n")
    return answer != "n"


def handle(label, domain):
    """Identifiant LinkedIn ou GitHub, même si l'adresse entière est collée."""
    while True:
        value = ask(label)
        value = re.sub(rf"^(https?://)?(www\.)?{domain}/(in/)?", "", value)
        value = value.strip("/@")
        if re.fullmatch(r"[\w\-.]*", value):
            return escape(value)
        print(tr("Saisissez seulement l'identifiant.", "Enter the handle only."))


def bullets():
    items = []
    print(tr("Réalisations, une par ligne (ligne vide pour finir).",
             "Achievements, one per line (empty line to finish)."))
    while item := ask("  -"):
        items.append(rf"  \item{{}} {escape(item)}")
    if not items:
        return ""
    return "\\begin{cvitems}\n" + "\n".join(items) + "\n\\end{cvitems}\n"


def repeat(title, first, build):
    """Répète une saisie tant que le premier champ n'est pas vide."""
    print(f"\n== {title} == " + tr("(Entrée pour passer ou finir)",
                                   "(Enter to skip or finish)"))
    entries = []
    while value := ask(first):
        entries.append(build(escape(value)))
    return "".join(entries)


def field(fr, en, required=False):
    return escape(ask(tr(fr, en), required=required))


def entry(title):
    org = field("Organisme", "Organization")
    place = field("Lieu", "Place")
    dates = field("Dates (ex. 10/2025 -- 06/2026)",
                  "Dates (e.g. 10/2025 -- 06/2026)")
    return f"\\cventry{{{title}}}{{{org}}}{{{place}}}{{{dates}}}\n" + bullets()


def project(name):
    tech = field("Technologies", "Technologies")
    date = field("Date", "Date")
    repo = ask(tr("Nom du dépôt GitHub (facultatif)",
                  "GitHub repository name (optional)"))
    repo = re.sub(r"[^A-Za-z0-9._-]", "", repo)
    link = f"\\cvrepo{{{repo}}}\n" if repo else ""
    return f"\\cvproject{{{name}}}{{{tech}}}{{{date}}}\n" + link + bullets()


def skill(category):
    return f"\\cvskill{{{category}}}{{{field('Liste', 'List', True)}}}\n"


def language(name):
    return f"\\cvlanguage{{{name}}}{{{field('Niveau', 'Level', True)}}}\n"


def certificate(name):
    org = field("Organisme", "Issuer")
    return f"\\cvcert{{{name}}}{{{org}}}{{{field('Date', 'Date')}}}\n"


def build_cv():
    print("\n== " + tr("Identité", "Identity") + " ==")
    lines = []
    for command, value in (
        ("cvname", field("Nom complet", "Full name", True)),
        ("cvheadline", field("Titre du CV", "Headline")),
        ("cvlocation", field("Ville, pays", "City, country")),
        ("cvphone", field("Téléphone", "Phone")),
        ("cvemail", field("E-mail", "E-mail", True)),
        ("cvlinkedin", handle(tr("Identifiant LinkedIn", "LinkedIn handle"),
                              r"linkedin\.com")),
        ("cvgithub", handle(tr("Identifiant GitHub", "GitHub handle"),
                            r"github\.com")),
    ):
        if value:
            lines.append(f"\\{command}{{{value}}}")

    blocks = {}
    summary = field("\nProfil en une ou deux phrases",
                    "\nSummary in one or two sentences")
    if summary:
        blocks["summary"] = summary + "\n"
    blocks["experience"] = repeat(tr("Expérience", "Experience"),
                                  tr("Poste", "Position"), entry)
    blocks["education"] = repeat(tr("Formation", "Education"),
                                 tr("Diplôme", "Degree"), entry)
    blocks["projects"] = repeat(tr("Projets", "Projects"),
                                tr("Nom du projet", "Project name"), project)
    blocks["skills"] = repeat(tr("Compétences", "Skills"),
                              tr("Catégorie", "Category"), skill)
    blocks["languages"] = repeat(tr("Langues", "Languages"),
                                 tr("Langue", "Language"), language)
    blocks["certifications"] = repeat("Certifications",
                                      tr("Intitulé", "Title"), certificate)
    for key, body in blocks.items():
        if body:
            lines.append(f"\n\\cvblock{{{key}}}{{%\n{body}}}")
    return "\n".join(lines) + "\n"


def build_letter(lang):
    french = lang == "fr"
    print("\n== " + tr("Lettre de motivation", "Cover letter") + " ==")
    print(tr("Destinataire, une ligne à la fois (ligne vide pour finir).",
             "Recipient, one line at a time (empty line to finish)."))
    recipient = []
    while line := ask("  >", required=not recipient):
        recipient.append(escape(line))
    today = datetime.date.today()
    date = (f"le {today.day} {MONTHS[today.month - 1]} {today.year}" if french
            else f"{today.day} {today:%B %Y}")
    date = escape(ask(tr("Lieu et date", "Place and date"), date))
    subject = field("Objet", "Subject", True)
    opening = escape(ask(tr("Formule d'appel", "Opening"),
                         "Madame, Monsieur," if french
                         else "Dear Hiring Manager,"))
    print(tr("Paragraphes, un par ligne (ligne vide pour finir).",
             "Paragraphs, one per line (empty line to finish)."))
    paragraphs = []
    while text := ask("  >", required=not paragraphs):
        paragraphs.append(escape(text))
    closing = escape(ask(tr("Formule de politesse", "Closing"),
                         "Cordialement," if french else "Yours faithfully,"))
    # {} : empêche une ligne commençant par * ou [ d'être lue comme une option
    lines = "\\\\{}".join(recipient)
    return (f"\\cvrecipient{{{lines}}}\n"
            f"\\cvdate{{{date}}}\n\\cvsubject{{{subject}}}\n"
            f"\\cvopening{{{opening}}}\n\\cvletterbody{{%\n"
            + "\n\n".join(paragraphs)
            + f"\n}}\n\\cvclosing{{{closing}}}\n")


def backup():
    existing = [TARGET / name for name in FILES if (TARGET / name).exists()]
    if not existing:
        return None
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    folder = TARGET / "sauvegardes" / stamp
    folder.mkdir(parents=True)
    for path in existing:
        shutil.copy2(path, folder / path.name)
    return folder


def compile_pdf(name):
    """Compile name.tex dans build/ et explique l'échec éventuel."""
    (ROOT / "build").mkdir(exist_ok=True)
    pdf = ROOT / "build" / f"{name}.pdf"
    done = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
         "-output-directory=build", f"{name}.tex"],
        cwd=ROOT, capture_output=True, encoding="utf-8", errors="replace")
    if done.returncode == 0:
        print(f"  OK  build/{pdf.name}")
        return True
    errors = [line for line in done.stdout.splitlines() if line.startswith("!")]
    print(tr(f"  ECHEC de {name}.tex", f"  {name}.tex FAILED"))
    print("\n".join(errors[:3]))
    print(tr(f"  Détails : build/{name}.log", f"  Details: build/{name}.log"))
    return False


def main():
    global UI
    UI = choose("Langue de l'assistant / Wizard language", ["fr", "en"], "fr")
    lang = choose(tr("Langue du CV", "CV language"), ["fr", "en"], UI)
    themes = sorted(p.name for p in (ROOT / "themes").iterdir() if p.is_dir())
    print("\n" + tr("Thèmes : ", "Themes: ") + ", ".join(themes))
    theme = choose(tr("Thème", "Theme"), themes, "classic")
    cv = build_cv()
    letter = (build_letter(lang)
              if yes("\n" + tr("Créer aussi une lettre de motivation ?",
                               "Also write a cover letter?"), "y") else None)

    TARGET.mkdir(exist_ok=True)
    saved = backup()
    (TARGET / "cv-content.tex").write_text(cv, encoding="utf-8")
    (TARGET / "settings.tex").write_text(
        f"\\def\\cvmylang{{{lang}}}\n\\def\\cvmytheme{{{theme}}}\n",
        encoding="utf-8")
    if letter:
        (TARGET / "letter-content.tex").write_text(letter, encoding="utf-8")

    print("\n" + tr("Fichiers écrits dans mon-cv/.", "Files written to mon-cv/."))
    if saved:
        print(tr("Ancienne version sauvegardée dans ",
                 "Previous version saved in ") + str(saved.relative_to(ROOT)))
    names = ["main"] + (["letter"] if letter else [])
    if shutil.which("pdflatex") is None:
        print(tr("pdflatex est introuvable : voir docs/fr/installation.md. "
                 "Vos réponses sont enregistrées.",
                 "pdflatex not found: see docs/en/install.md. "
                 "Your answers are saved."))
        return 0
    print("\n" + tr("Compilation...", "Building..."))
    results = [compile_pdf(name) for name in names]
    return 0 if all(results) else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (KeyboardInterrupt, EOFError):
        print("\nAnnulé, rien n'a été écrit / Cancelled, nothing written.")
        sys.exit(1)
