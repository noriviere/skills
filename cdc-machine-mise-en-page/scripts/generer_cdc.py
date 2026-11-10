# -*- coding: utf-8 -*-
"""Génère le CdC mis en page (.docx) depuis la source Markdown qui fait foi.
Usage : python3 generer_cdc.py cdc.md glossaire.md synoptique.png frise.png sortie.docx [charte.md]
Un glossaire ou une image absents se notent « - ».
Le fond ne se corrige jamais ici : on corrige le .md et on relance.
charte.md : lignes « clé : valeur » (societe, reference, contact, logo, accent, police,
sous_titre, confidentialite, legende_synoptique, legende_frise). Clé absente = valeur par défaut ou « à compléter »."""
import re, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC, GLO, SYN, FRI, OUT = sys.argv[1:6]
CH = {}
if len(sys.argv) > 6:
    for l in open(sys.argv[6], encoding='utf-8'):
        m = re.match(r'^\s*[-*]?\s*`?(\w+)`?\s*:\s*(.+?)\s*$', l)
        if m and not m.group(2).startswith('['): CH[m.group(1).lower()] = m.group(2)
ACCENT = CH.get('accent', '1F4E79').lstrip('#'); ACCENT_CLAIR = 'EAF1F8'; GRIS = '4A5560'; AMBRE = 'B07A1A'; AMBRE_CLAIR = 'FCF3E3'
POLICE = CH.get('police', 'Calibri')
CHAMP = '[à compléter]'
# critère de jalon : « - **<code>** (<méthode>) : <critère> », quel que soit le code du jalon
CRIT = re.compile(r'^- \*\*([^*]+)\*\* \(([^)]+)\) : (.*)$')
EXI_H = re.compile(r'^(EXI-[\w-]+)\s*(?:[·:–-]\s*)?(.*)$')
ABSENT = ('-', '')

doc = Document()
st = doc.styles
st['Normal'].font.name = POLICE; st['Normal'].font.size = Pt(10)
st['Normal'].element.rPr.rFonts.set(qn('w:eastAsia'), POLICE)
st['Normal'].paragraph_format.space_after = Pt(4); st['Normal'].paragraph_format.line_spacing = 1.1
for n, sz, sb, sa in (('Heading 1', 16, 18, 6), ('Heading 2', 12.5, 12, 4), ('Heading 3', 11, 10, 3)):
    s = st[n]; s.font.name = POLICE; s.font.size = Pt(sz); s.font.bold = True
    s.font.color.rgb = RGBColor.from_string(ACCENT); s.font.italic = False
    s.element.rPr.rFonts.set(qn('w:asciiTheme'), '') if False else None
    rf = s.element.rPr.rFonts
    for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme'):
        if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
    rf.set(qn('w:ascii'), POLICE); rf.set(qn('w:hAnsi'), POLICE)
    s.paragraph_format.space_before = Pt(sb); s.paragraph_format.space_after = Pt(sa)
    s.paragraph_format.keep_with_next = True
for n in ('List Bullet', 'List Bullet 2'):
    st[n].font.name = POLICE; st[n].font.size = Pt(10)
    st[n].paragraph_format.space_after = Pt(2)

sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.left_margin = sec.right_margin = Cm(2); sec.top_margin = Cm(2.2); sec.bottom_margin = Cm(2)
LARG = sec.page_width - sec.left_margin - sec.right_margin

def shade(el, fill):
    pr = el.get_or_add_tcPr() if el.tag.endswith('}tc') else el.get_or_add_pPr()
    s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), fill)
    pr.append(s)

def borders_tbl(tbl, color='C9D3DD', sz=4, inside=True):
    tblPr = tbl._tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for e in ('top', 'left', 'bottom', 'right') + (('insideH', 'insideV') if inside else ()):
        x = OxmlElement('w:' + e); x.set(qn('w:val'), 'single'); x.set(qn('w:sz'), str(sz)); x.set(qn('w:color'), color); b.append(x)
    tblPr.append(b)

def cell_margins(tbl, top=50, bot=50, left=90, right=90):
    m = OxmlElement('w:tblCellMar')
    for k, v in (('top', top), ('bottom', bot), ('left', left), ('right', right)):
        x = OxmlElement('w:' + k); x.set(qn('w:w'), str(v)); x.set(qn('w:type'), 'dxa'); m.append(x)
    tbl._tbl.tblPr.append(m)

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr(); x = OxmlElement('w:tblHeader'); x.set(qn('w:val'), 'true'); trPr.append(x)

def no_split(row):
    trPr = row._tr.get_or_add_trPr(); x = OxmlElement('w:cantSplit'); x.set(qn('w:val'), 'true'); trPr.append(x)

def field(par, instr, placeholder='1', size=None, color=None, bold=False):
    def r(t=None):
        run = par.add_run();
        if size: run.font.size = size
        if color: run.font.color.rgb = RGBColor.from_string(color)
        run.bold = bold
        return run
    a = r(); fc = OxmlElement('w:fldChar'); fc.set(qn('w:fldCharType'), 'begin'); a._r.append(fc)
    b = r(); it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = ' %s ' % instr; b._r.append(it)
    c = r(); fc = OxmlElement('w:fldChar'); fc.set(qn('w:fldCharType'), 'separate'); c._r.append(fc)
    d = r(); d.text = placeholder
    e = r(); fc = OxmlElement('w:fldChar'); fc.set(qn('w:fldCharType'), 'end'); e._r.append(fc)

_bm = [0]
def bookmark(par, name):
    _bm[0] += 1
    s = OxmlElement('w:bookmarkStart'); s.set(qn('w:id'), str(_bm[0])); s.set(qn('w:name'), name)
    e = OxmlElement('w:bookmarkEnd'); e.set(qn('w:id'), str(_bm[0]))
    par._p.insert(1 if par._p.pPr is not None else 0, s); par._p.append(e)

def set_widths(t, widths):
    """Largeurs fixes (EMU), respectées par Word et LibreOffice."""
    t.autofit = False
    tblPr = t._tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    tw = tblPr.find(qn('w:tblW'))
    if tw is None: tw = OxmlElement('w:tblW'); tblPr.append(tw)
    tw.set(qn('w:w'), str(int(sum(widths) / 635))); tw.set(qn('w:type'), 'dxa')
    grid = t._tbl.tblGrid
    for k, gc in enumerate(grid.findall(qn('w:gridCol'))): gc.set(qn('w:w'), str(int(widths[k] / 635)))
    for row in t.rows:
        for k, c in enumerate(row.cells): c.width = widths[k]

def tabs_droite(par):
    pPr = par._p.get_or_add_pPr(); tabs = OxmlElement('w:tabs')
    for pos, val in ((4513, 'clear'), (9026, 'clear'), (4680, 'clear'), (9360, 'clear'), (int(LARG / 635), 'right')):
        tb = OxmlElement('w:tab'); tb.set(qn('w:val'), val); tb.set(qn('w:pos'), str(pos)); tabs.append(tb)
    pPr.append(tabs)

INL = re.compile(r'(\*\*[^*]+\*\*|\*[^*\s][^*]*\*)')
def inline(par, text, size=None, color=None, bold=False):
    text = re.sub(r' ([»:;?!])', '\u00a0\\1', text).replace('« ', '«\u00a0')
    for part in INL.split(text):
        if not part: continue
        if part.startswith('**'): run = par.add_run(part[2:-2]); run.bold = True
        elif part.startswith('*') and part.endswith('*') and len(part) > 2: run = par.add_run(part[1:-1]); run.italic = True; run.bold = bold
        else: run = par.add_run(part); run.bold = bold or None
        if size: run.font.size = size
        if color: run.font.color.rgb = RGBColor.from_string(color)

def md_table(rows, widths=None, first_col_bold=False, header=True):
    cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows if not re.match(r'^\|[-| :]+\|$', r.strip())]
    n = max(len(r) for r in cells)
    t = doc.add_table(rows=len(cells), cols=n); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    borders_tbl(t); cell_margins(t)
    for i, r in enumerate(cells):
        no_split(t.rows[i])  # une ligne ne se coupe jamais entre deux pages
        for j in range(n):
            c = t.cell(i, j); p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            txt = r[j] if j < len(r) else ''
            if header and i == 0:
                shade(c._tc, ACCENT); inline(p, txt.replace('**', ''), size=Pt(9), color='FFFFFF', bold=True)
            else:
                inline(p, txt, size=Pt(9), bold=(first_col_bold and j == 0))
                if i % 2 == 0 and header: shade(c._tc, 'F4F6F8')
    if header: repeat_header(t.rows[0])
    if not widths:
        # poids = texte le plus long, borné ; jamais plus étroit que le mot le plus long (évite « Anne/xe »)
        def mot(j): return max((len(w) for r in cells if j < len(r) for w in r[j].replace('**', '').split()), default=4)
        widths = [max(min(max(len(r[j].replace('**', '')) if j < len(r) else 0 for r in cells), 60), int(mot(j) * 1.4) + 4, 10) for j in range(n)]
    tot = sum(widths); set_widths(t, [int(LARG * w / tot) for w in widths])
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def image(path, width_cm, legende=None):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(path, width=Cm(width_cm))
    if legende:
        l = doc.add_paragraph(); l.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = l.add_run(legende); r.italic = True; r.font.size = Pt(9); r.font.color.rgb = RGBColor.from_string(GRIS)

# ---------------------------------------------------------------- lecture source
lines = open(SRC, encoding='utf-8').read().split('\n')
titre = lines[0].lstrip('# ').strip()
meta = {}
i = 1
while i < len(lines) and not lines[i].startswith('## '):
    m = re.match(r'^\| \*\*(.+?)\*\* \| (.+) \|$', lines[i])
    if m: meta[m.group(1)] = m.group(2)
    i += 1
version = meta.get('Version', '')
vnum = version.split('·')[0].strip()

# ---------------------------------------------------------------- page de garde
for _ in range(5): doc.add_paragraph()
p = doc.add_paragraph(); r = p.add_run('CAHIER DES CHARGES'); r.font.size = Pt(13); r.bold = True
r.font.color.rgb = RGBColor.from_string(AMBRE); p.paragraph_format.space_after = Pt(6)
p = doc.add_paragraph(); r = p.add_run(titre.split('·', 1)[1].strip() if '·' in titre else titre)
r.font.size = Pt(28); r.bold = True; r.font.color.rgb = RGBColor.from_string(ACCENT)
p = doc.add_paragraph(); r = p.add_run(CH.get('sous_titre', '')); r.font.size = Pt(14); r.font.color.rgb = RGBColor.from_string(GRIS)
p.paragraph_format.space_after = Pt(36)
t = doc.add_table(rows=0, cols=2); borders_tbl(t, color=ACCENT, sz=6, inside=False); cell_margins(t, 80, 80, 140, 140)
for k, v in (('Émetteur', CH.get('societe', '[Société à compléter]')), ('Référence', CH.get('reference', CHAMP)), ('Version', version),
             ('Destinataire', meta.get('Destinataire', '')), ('Contact', CH.get('contact', '[Nom, fonction, téléphone, courriel à compléter]'))):
    row = t.add_row(); a, b = row.cells
    shade(a._tc, ACCENT_CLAIR)
    inline(a.paragraphs[0], k, bold=True, color=ACCENT); inline(b.paragraphs[0], v)
    for c in (a, b): c.paragraphs[0].paragraph_format.space_after = Pt(0)
set_widths(t, [Cm(4), LARG - Cm(4)])
for _ in range(8): doc.add_paragraph()
p = doc.add_paragraph()
if CH.get('logo'): p.add_run().add_picture(CH['logo'], height=Cm(2))
else: r = p.add_run('[Logo]'); r.font.color.rgb = RGBColor.from_string('A0A8B0'); r.font.size = Pt(11)
p = doc.add_paragraph()
r = p.add_run(CH.get('confidentialite', 'Document confidentiel, remis à ses seuls destinataires. Il ne peut être reproduit ni communiqué à des tiers sans accord écrit de l\'émetteur.'))
r.font.size = Pt(8.5); r.italic = True; r.font.color.rgb = RGBColor.from_string(GRIS)

# section principale : en-tête et pied
new = doc.add_section(WD_SECTION.NEW_PAGE)
new.different_first_page_header_footer = False
doc.sections[0].different_first_page_header_footer = True
new.header.is_linked_to_previous = False; new.footer.is_linked_to_previous = False
hp = new.header.paragraphs[0]
tabs_droite(hp)
r = hp.add_run(titre); r.font.size = Pt(8.5); r.font.color.rgb = RGBColor.from_string(ACCENT); r.bold = True
r = hp.add_run('\tRéf. %s · %s' % (CH.get('reference', CHAMP), vnum)); r.font.size = Pt(8.5); r.font.color.rgb = RGBColor.from_string(GRIS)
pPr = hp._p.get_or_add_pPr(); bd = OxmlElement('w:pBdr'); bt = OxmlElement('w:bottom')
for k, v in (('val', 'single'), ('sz', '6'), ('space', '4'), ('color', ACCENT)): bt.set(qn('w:' + k), v)
bd.append(bt); pPr.append(bd)
fp = new.footer.paragraphs[0]; tabs_droite(fp)
r = fp.add_run('Confidentiel'); r.font.size = Pt(8.5); r.font.color.rgb = RGBColor.from_string(GRIS)
r = fp.add_run('\tPage '); r.font.size = Pt(8.5); r.font.color.rgb = RGBColor.from_string(GRIS)
field(fp, 'PAGE', size=Pt(8.5), color=GRIS)
r = fp.add_run(' / '); r.font.size = Pt(8.5); r.font.color.rgb = RGBColor.from_string(GRIS)
field(fp, 'NUMPAGES', size=Pt(8.5), color=GRIS)

# sommaire
p = doc.add_paragraph(); r = p.add_run('Sommaire'); r.bold = True; r.font.size = Pt(16); r.font.color.rgb = RGBColor.from_string(ACCENT); p.paragraph_format.space_after = Pt(10)
p = doc.add_paragraph(); field(p, 'TOC \\o "1-2" \\h \\z \\u', placeholder='(sommaire : mettre à jour les champs)')
doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
doc.add_paragraph('Fiche du document', style='Heading 1')
_fiche = [l for l in lines[1:i] if l.startswith('|')]
if _fiche: md_table(_fiche, widths=[1, 4], first_col_bold=True, header=False)

# ---------------------------------------------------------------- corps
exigences = []  # (id, titre, bookmark)
CHOIX = re.compile(r'\s*\*\((choix assumés? : [^)]*(?:\([^)]*\)[^)]*)*)\)\*\s*$')

def flush_exi(ex):
    if not ex: return
    hid, htitre, choix, body = ex
    bm = 'EXI_' + re.sub(r'\W', '_', hid)
    exigences.append((hid, htitre, bm))
    # bandeau
    t = doc.add_table(rows=1, cols=1); cell_margins(t, 60, 60, 120, 120)
    c = t.cell(0, 0); shade(c._tc, ACCENT); set_widths(t, [LARG])
    p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0); p.paragraph_format.keep_with_next = True
    r = p.add_run(hid); r.bold = True; r.font.size = Pt(10.5); r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    r = p.add_run('   ' + htitre); r.font.size = Pt(10.5); r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    bookmark(p, bm); no_split(t.rows[0])
    if choix:
        c2 = t.add_row().cells[0]; shade(c2._tc, AMBRE_CLAIR)
        p = c2.paragraphs[0]; p.paragraph_format.space_after = Pt(0); p.paragraph_format.keep_with_next = True
        r = p.add_run('CHOIX IMPOSÉ  '); r.bold = True; r.font.size = Pt(8.5); r.font.color.rgb = RGBColor.from_string(AMBRE)
        txt = choix.split(':', 1)[1].strip()
        r = p.add_run(txt[0].upper() + txt[1:]); r.font.size = Pt(9); r.font.color.rgb = RGBColor.from_string('5C4A1E')
    sp = doc.add_paragraph(); sp.paragraph_format.space_after = Pt(0); sp.paragraph_format.keep_with_next = True
    sp.runs or sp.add_run().font.size  # vide
    sp.paragraph_format.line_spacing = Pt(4)
    crits, rest = [], []
    for l in body:
        m = CRIT.match(l)
        if m: crits.append(m.groups())
        else: rest.append(l)
    render_block(rest)
    if crits:
        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(2); p.paragraph_format.keep_with_next = True
        r = p.add_run('Vérification'); r.bold = True; r.font.size = Pt(9); r.font.color.rgb = RGBColor.from_string(ACCENT)
        t = doc.add_table(rows=1, cols=3); borders_tbl(t); cell_margins(t, 40, 40, 80, 80)
        for j, h in enumerate(('Jalon', 'Méthode', 'Critère')):
            c = t.cell(0, j); shade(c._tc, ACCENT_CLAIR); p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            r = p.add_run(h); r.bold = True; r.font.size = Pt(8.5); r.font.color.rgb = RGBColor.from_string(ACCENT)
        repeat_header(t.rows[0])
        for jal, meth, crit in crits:
            row = t.add_row(); no_split(row); a, b, c = row.cells
            for x in (a, b, c): x.paragraphs[0].paragraph_format.space_after = Pt(0)
            inline(a.paragraphs[0], jal, size=Pt(9), bold=True, color=ACCENT)
            inline(b.paragraphs[0], meth, size=Pt(9), color=GRIS)
            inline(c.paragraphs[0], crit[0].upper() + crit[1:], size=Pt(9))
        set_widths(t, [Cm(1.5), Cm(2.2), LARG - Cm(3.7)])
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

_syn = [False]
def render_block(block):
    k = 0
    while k < len(block):
        l = block[k]
        if not l.strip(): k += 1; continue
        if l.startswith('|'):
            rows = []
            while k < len(block) and block[k].startswith('|'): rows.append(block[k]); k += 1
            md_table(rows); continue
        if l.startswith('```'):
            k += 1; code = []
            while k < len(block) and not block[k].startswith('```'): code.append(block[k]); k += 1
            k += 1
            if SYN not in ABSENT and not _syn[0]:
                _syn[0] = True
                image(SYN, 17, CH.get('legende_synoptique', 'Figure 1 · Synoptique des fonctions et de leurs échanges'))
            else:
                for c in code:
                    p = doc.add_paragraph(); r = p.add_run(c); r.font.name = 'Consolas'; r.font.size = Pt(8.5); p.paragraph_format.space_after = Pt(0)
            continue
        if l.startswith('- '):
            p = doc.add_paragraph(style='List Bullet'); inline(p, l[2:])
        elif l.startswith('  - '):
            p = doc.add_paragraph(style='List Bullet 2'); inline(p, l[4:])
        elif l.strip() == '---':
            pass
        else:
            p = doc.add_paragraph(); inline(p, l)
            if l.endswith(':'): p.paragraph_format.keep_with_next = True
        k += 1

cur = None; buf = []
def flush_buf():
    global buf
    render_block(buf); buf = []
for l in lines[i:]:
    mexi = EXI_H.match(re.sub(r'^#{2,6}\s+', '', l)) if re.match(r'^#{2,6}\s+EXI-', l) else None
    if mexi:
        if cur: flush_exi(cur)
        else: flush_buf()
        hid, h = mexi.group(1), mexi.group(2).strip(); choix = None
        m = CHOIX.search(h)
        if m: choix = m.group(1); h = h[:m.start()].strip()
        cur = (hid, h, choix, []); continue
    if l.startswith('#'):
        if cur: flush_exi(cur); cur = None
        else: flush_buf()
        lvl = len(l) - len(l.lstrip('#'))
        txt = l.lstrip('#').strip()
        if lvl == 2 and txt[:1].isdigit() and not txt.startswith('1.') and not txt.startswith('1 '):
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        doc.add_paragraph(txt, style='Heading %d' % min(lvl - 1, 3) if lvl > 1 else 'Heading 1')
        if lvl == 2 and txt.startswith('2. ') and FRI not in ABSENT:  # frise des jalons en tête du chapitre 2 (contexte projet)
            image(FRI, 17, CH.get('legende_frise', 'Figure 2 · Jalons du projet'))
        continue
    (cur[3] if cur else buf).append(l)
if cur: flush_exi(cur)
else: flush_buf()

# ---------------------------------------------------------------- annexe A5 glossaire
gl = open(GLO, encoding='utf-8').read().split('\n') if GLO not in ABSENT else []
if gl:
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    doc.add_paragraph('Annexe A5 · Glossaire', style='Heading 1')
k = 0
while k < len(gl) and not (gl[k].startswith('>') or gl[k].startswith('|')): k += 1
rows = []
for l in gl[k:]:
    if l.startswith('>'):
        p = doc.add_paragraph(); inline(p, l.lstrip('> '), color=GRIS); p.runs and None
    elif l.startswith('|'): rows.append(l)
    elif rows: md_table(rows, widths=[1.3, 4, 1.6], first_col_bold=True); rows = []
    elif l.startswith('#'): doc.add_paragraph(l.lstrip('#').strip(), style='Heading 2')
    elif l.strip(): inline(doc.add_paragraph(), l)
if rows: md_table(rows, widths=[1.3, 4, 1.6], first_col_bold=True)

# ---------------------------------------------------------------- index des exigences
doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
doc.add_paragraph('Index des exigences', style='Heading 1')
# tri : préfixes dans leur ordre d'apparition dans le CdC, puis numéro croissant
_pref = []
def cle(e):
    m = re.match(r'EXI-(?:(.*)-)?(\d+)\D*$', e[0])
    p, n = (m.group(1) or '', int(m.group(2))) if m else (e[0], 0)
    if p not in _pref: _pref.append(p)
    return (_pref.index(p), n, e[0])
for _e in exigences: cle(_e)
ex = sorted(exigences, key=cle)
t = doc.add_table(rows=1, cols=3); borders_tbl(t); cell_margins(t, 25, 25, 80, 80)
for j, h in enumerate(('Exigence', 'Titre', 'Page')):
    c = t.cell(0, j); shade(c._tc, ACCENT); r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(8.5); r.font.color.rgb = RGBColor(255, 255, 255)
repeat_header(t.rows[0])
for hid, ht, bm in ex:
    a, b, c = t.add_row().cells
    for x in (a, b, c): x.paragraphs[0].paragraph_format.space_after = Pt(0)
    inline(a.paragraphs[0], hid, size=Pt(8.5), bold=True, color=ACCENT); inline(b.paragraphs[0], ht, size=Pt(8.5))
    c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT; field(c.paragraphs[0], 'PAGEREF %s \\h' % bm, size=Pt(8.5))
set_widths(t, [Cm(3.2), LARG - Cm(4.7), Cm(1.5)])

doc.core_properties.title = titre; doc.core_properties.subject = 'Cahier des charges ' + version
# Word met à jour sommaire et numéros de page de l'index à l'ouverture
uf = OxmlElement('w:updateFields'); uf.set(qn('w:val'), 'true'); doc.settings.element.append(uf)
doc.save(OUT)
print('exigences', len(exigences))
