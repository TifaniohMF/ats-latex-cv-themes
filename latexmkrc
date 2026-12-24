# Permet à LaTeX de trouver la classe et les thèmes (local et Overleaf).
$ENV{'TEXINPUTS'} = './common//:./themes//:' . ($ENV{'TEXINPUTS'} // '');
$pdf_mode = 1;   # pdfLaTeX par défaut
