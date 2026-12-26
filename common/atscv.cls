% =====================================================================
% atscv.cls : classe de base commune à tous les thèmes
% Options : fr (défaut) | en, et toute option d'article (10pt, 11pt, a4paper...)
% =====================================================================
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{common/atscv}[2026/12/24 v0.1 CV compatibles ATS]

% --- Options ----------------------------------------------------------
\newcommand*\ats@lang{fr}
\DeclareOption{fr}{\renewcommand*\ats@lang{fr}}
\DeclareOption{en}{\renewcommand*\ats@lang{en}}
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{article}}
\ExecuteOptions{fr}
\PassOptionsToClass{11pt,a4paper}{article}
\ProcessOptions\relax
\LoadClass{article}

% --- Moteur et extraction Unicode --------------------------------------
\RequirePackage{iftex}
\ifPDFTeX
  \input{glyphtounicode}        % table glyphe -> Unicode
  \pdfgentounicode=1            % écrit cette table dans le PDF
  \pdfinterwordspaceon          % vraies espaces entre les mots
  \RequirePackage[T1]{fontenc}  % é, è, ç = un seul caractère
  \RequirePackage[utf8]{inputenc}
  \RequirePackage{lmodern}
  % On coupe seulement les ligatures "f" (fi, fl, ff) ; "--" reste actif.
  \RequirePackage{microtype}
  \DisableLigatures[f]{encoding=*,family=*}
\else
  \RequirePackage{fontspec}
  \defaultfontfeatures{Ligatures={TeX,NoCommon}}
  \setmainfont{Latin Modern Roman}
  \setsansfont{Latin Modern Sans}
\fi

% --- Paquets communs ---------------------------------------------------
\RequirePackage{geometry}
\RequirePackage{xcolor}
\RequirePackage{enumitem}
\RequirePackage{titlesec}
\RequirePackage[hidelinks,bookmarks=false,pdfpagelabels=false]{hyperref}
\hypersetup{pdflang={\ats@lang}}
\definecolor{cvaccent}{HTML}{000000}  % redéfini par les thèmes

\RequirePackage{common/atscv-i18n}
\RequirePackage{common/atscv-macros}
\RequirePackage{common/atscv-letter}

% --- Texte lisible par une machine --------------------------------------
\pagestyle{empty}          % aucune information en en-tête ou pied de page
\setlength{\parindent}{0pt}
\hyphenpenalty=10000       % pas de mot coupé en fin de ligne
\exhyphenpenalty=10000
\AtBeginDocument{\raggedright}

% --- Choix du thème : \atstheme{classic} --------------------------------
\newcommand*\atstheme[1]{\RequirePackage{themes/#1/theme-#1}}
\@onlypreamble\atstheme
