# -*- coding: utf-8 -*-
"""Contrôles bloquants après génération (skill cdc-machine-mise-en-page, étape 4).
Usage : python3 controles.py cdc.md cdc.pdf cdc.docx classeur-source.xlsx classeur-mis-en-forme.xlsx
Sortie : une ligne OK / ÉCHEC par contrôle ; code retour 1 si un contrôle échoue."""
import re, sys
import pypdf, openpyxl
from docx import Document

MD, PDF, DOCX, XS, XM = sys.argv[1:6]
src = open(MD, encoding='utf-8').read()
T = [p.extract_text() for p in pypdf.PdfReader(PDF).pages]
res = []
def ctl(nom, ok, detail=''):
    res.append(ok); print(('OK     ' if ok else 'ÉCHEC  ') + nom + (' : ' + detail if detail else ''))

ids, crit, dans = [], 0, False
for l in src.split('\n'):
    m = re.match(r'^#{2,6}\s+(EXI-[\w-]+)', l)
    if m: ids.append(m.group(1)); dans = True
    elif l.startswith('#'): dans = False
    elif dans and re.match(r'^- \*\*[^*]+\*\* \([^)]+\) : ', l): crit += 1
d = Document(DOCX)
# seuls les tableaux de vérification des fiches : en-têtes Jalon | Méthode | Critère
rows = sum(len(t.rows) - 1 for t in d.tables if len(t.columns) == 3 and [t.cell(0, k).text for k in range(3)] == ['Jalon', 'Méthode', 'Critère'])
manq = [i for i in ids if not any(re.search(r'^' + re.escape(i) + r'\s', t, re.M) for t in T)]
ctl('exigences présentes', not manq, '%d dans la source%s' % (len(ids), (', absentes : ' + ', '.join(manq)) if manq else ''))
ctl('critères', rows == crit, 'source %d, document %d' % (crit, rows))

toc = re.findall(r'^(.+?)(?:\.{3,}|\t|\s{2,})\s*(\d+)$', T[1], re.M)
bad = [h for h, p in toc if not any(l.strip() == h.strip() for l in T[int(p) - 1].split('\n'))]
ctl('sommaire', toc and not bad, '%d entrées%s' % (len(toc), (', fausses : ' + '; '.join(bad)) if bad else ''))

ix = [k for k, t in enumerate(T) if 'Index des exigences' in t.split('\n')[1:3]]
ent = re.findall(r'^(EXI-[\w-]+) (.+?) (\d+)$', '\n'.join(T[ix[-1]:]), re.M) if ix else []
bad = [i for i, _, p in ent if not re.search(r'^' + re.escape(i) + r'\s', T[int(p) - 1], re.M)]
ctl('index', len(ent) == len(ids) and not bad, '%d entrées%s' % (len(ent), (', fausses : ' + ', '.join(bad)) if bad else ''))

# mot coupé dans une cellule : ligne d'un seul fragment qui est le début d'un mot d'en-tête ou du texte voisin
coup = []
for k, t in enumerate(T):
    L = t.split('\n')
    for a, b in zip(L, L[1:]):
        if re.fullmatch(r'[A-Za-zÀ-ÿ]{2,6}', a.strip()) and b[:1].islower() and (a.strip() + b.split()[0]) in src:
            coup.append('p.%d « %s/%s »' % (k + 1, a.strip(), b.split()[0]))
ctl('mots coupés dans les tableaux', not coup, ', '.join(coup[:5]))

a, b = openpyxl.load_workbook(XS), openpyxl.load_workbook(XM)
diff = [s for s in a.sheetnames if [c.value for r in a[s] for c in r] != [c.value for r in b[s] for c in r]]
ctl('classeur identique à la source', not diff, ', '.join(diff))

sys.exit(0 if all(res) else 1)
