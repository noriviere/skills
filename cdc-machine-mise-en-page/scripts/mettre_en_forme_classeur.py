# -*- coding: utf-8 -*-
"""Met en forme le classeur de validation (annexe A4) sans en changer le contenu.
Usage : python3 mettre_en_forme_classeur.py entree.xlsx sortie.xlsx [version]"""
import sys
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation

SRC, OUT = sys.argv[1:3]
VERSION = sys.argv[3] if len(sys.argv) > 3 else ""  # ex. « v2 »
ACCENT, CLAIR, GRIS = '1F4E79', 'EAF1F8', 'F4F6F8'
STATUTS = {  # texte, fond, police
    'À faire': ('EDEFF2', '4A5560'),
    'Conforme': ('D9EFDF', '1E6B34'),
    'Non conforme': ('F8D7D5', '9B2C22'),
    'Réserve': ('FCEBC9', '8A5A0B'),
    'N.A.': ('F4F6F8', '7A8490'),
}
LARGEURS = {'id': 13, 'exigence': 30, 'critère': 60, 'critere': 60, 'méthode': 20, 'methode': 20, 'statut': 14, 'commentaire': 30, 'date': 12, 'vérifié': 18, 'verifie': 18, 'jalon': 10}
F = 'Calibri'
fin = Side(style='thin', color='C9D3DD')
bord = Border(left=fin, right=fin, top=fin, bottom=fin)
wb = load_workbook(SRC)

for ws in wb.worksheets:
    ws.sheet_properties.tabColor = ACCENT if ws.title != 'Synthèse' else 'B07A1A'
    ws.page_setup.orientation = 'landscape'; ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins.left = ws.page_margins.right = 0.5; ws.page_margins.top = 0.7; ws.page_margins.bottom = 0.6
    ws.oddHeader.left.text = ("Annexe A4 · Classeur de validation · " + VERSION).rstrip(" ·"); ws.oddHeader.left.size = 8
    ws.oddHeader.right.text = "Feuille &A"; ws.oddHeader.right.size = 8
    ws.oddFooter.left.text = "Confidentiel"; ws.oddFooter.left.size = 8
    ws.oddFooter.right.text = "Page &P / &N"; ws.oddFooter.right.size = 8

    if ws.title == 'Synthèse':
        ws['A1'].font = Font(name=F, size=15, bold=True, color=ACCENT)
        ws['A2'].font = Font(name=F, size=10, italic=True, color='4A5560')
        ws['A2'].alignment = Alignment(wrap_text=True, vertical='top')
        ws.merge_cells('A2:I2'); ws.row_dimensions[2].height = 32
        for r in ws.iter_rows():
            for c in r:
                if c.row < 4 or c.value is None and c.row not in range(4, 12): continue
                if c.row in (4, 13) and c.value is not None:
                    c.font = Font(name=F, bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor=ACCENT)
                    c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True); c.border = bord
                elif c.row >= 5:
                    c.font = Font(name=F, size=10, bold=(c.column == 1 or c.row == 11)); c.border = bord
                    c.alignment = Alignment(vertical='top', horizontal='left' if c.column <= 3 and c.row >= 14 or c.column == 1 else 'center')
                    if c.row == 11: c.fill = PatternFill('solid', fgColor=CLAIR)
                    elif c.row % 2 == 0: c.fill = PatternFill('solid', fgColor=GRIS)
        for col, w in zip('ABCDEFGHI', (14, 34, 40, 9, 9, 9, 9, 9, 9)):
            ws.column_dimensions[col].width = w
        # couleurs des compteurs par statut
        for col, st in zip('CDEF', ('Conforme', 'Non conforme', 'Réserve', 'À faire')):
            ws[col + '4'].fill = PatternFill('solid', fgColor=STATUTS[st][0]); ws[col + '4'].font = Font(name=F, bold=True, color=STATUTS[st][1])
        ws.freeze_panes = 'A14'
        ws.print_title_rows = '13:13'
        continue

    n, nc = ws.max_row, ws.max_column
    from openpyxl.utils import get_column_letter as L
    tetes = [str(c.value or '').strip() for c in ws[1]]
    # la colonne du statut se repère par son en-tête, où qu'elle soit
    st_col = next((k + 1 for k, h in enumerate(tetes) if h.lower().startswith('statut')), None)
    for c in ws[1]:
        c.font = Font(name=F, bold=True, color='FFFFFF', size=10); c.fill = PatternFill('solid', fgColor=ACCENT)
        c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True); c.border = bord
    ws.row_dimensions[1].height = 30
    for row in ws.iter_rows(min_row=2, max_row=n, max_col=nc):
        for c in row:
            est_st = c.column == st_col
            c.font = Font(name=F, size=9.5, bold=(c.column == 1 or est_st))
            c.alignment = Alignment(vertical='top', wrap_text=not est_st, horizontal='center' if est_st else None)
            c.border = bord
            if c.row % 2 == 1 and not est_st: c.fill = PatternFill('solid', fgColor=GRIS)
    for k, h in enumerate(tetes):
        w = next((v for cle, v in LARGEURS.items() if h.lower().startswith(cle)), 20)
        ws.column_dimensions[L(k + 1)].width = w
    ws.freeze_panes = 'B2'; ws.auto_filter.ref = 'A1:%s%d' % (L(nc), max(n, 1))
    ws.print_title_rows = '1:1'
    if st_col and n >= 2:
        rng = '%s2:%s%d' % (L(st_col), L(st_col), n)
        for st, (fond, pol) in STATUTS.items():
            ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"%s"' % st],
                                          fill=PatternFill('solid', fgColor=fond, bgColor=fond), font=Font(color=pol, bold=True)))
        # liste déroulante : on garde celle d'origine, sinon on la crée
        if not ws.data_validations.dataValidation:
            dv = DataValidation(type='list', formula1='"%s"' % ','.join(STATUTS), allow_blank=True); dv.add(rng); ws.add_data_validation(dv)
        for dv in ws.data_validations.dataValidation:
            dv.showErrorMessage = True; dv.errorTitle = 'Statut'; dv.error = 'Choisir : ' + ', '.join(STATUTS) + '.'
            dv.showInputMessage = True; dv.promptTitle = 'Statut'; dv.prompt = ', '.join(STATUTS)

wb.save(OUT)
print('ok')
