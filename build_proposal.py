# -*- coding: utf-8 -*-
"""Builds the Bistro-Pub Manchester proposal package:
- Proposition-Refonte-Manchester.docx   (full strategic proposal)
- Proposition-Sommaire-Comparatif.docx  (1-page executive summary)
- Presentation-Manchester.pptx          (widescreen pitch deck)
"""
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pptx import Presentation
from pptx.util import Inches as PInches, Pt as PPt
from pptx.dml.color import RGBColor as PRGB
from pptx.enum.text import PP_ALIGN

# Palette (matches the demo site)
GREEN_DEEP = RGBColor(0x15, 0x29, 0x1D)
GREEN = RGBColor(0x1E, 0x3A, 0x28)
GOLD = RGBColor(0xB4, 0x8A, 0x3C)
GOLD_BRIGHT = RGBColor(0xC9, 0xA3, 0x56)
SLATE = RGBColor(0x33, 0x41, 0x55)
DARK = RGBColor(0x0F, 0x17, 0x2A)

DEMO_URL = 'https://manchester.jopism.com'


def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)


def head(doc, pre, title, sub):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(pre + '\n')
    r.font.size = Pt(8.5)
    r.font.bold = True
    r.font.color.rgb = GOLD
    r = p.add_run(title + '\n')
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = DARK
    r = p.add_run(sub)
    r.font.size = Pt(9)
    r.font.color.rgb = SLATE


def section(doc, title, size=12):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(title)
    r.font.size = Pt(size)
    r.font.bold = True
    r.font.color.rgb = GREEN


def bullets(doc, items, size=9.5):
    for b in items:
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_after = Pt(2)
        if isinstance(b, tuple):
            r = p.add_run(b[0] + ' — ')
            r.bold = True
            r.font.size = Pt(size)
            r.font.color.rgb = DARK
            r = p.add_run(b[1])
            r.font.size = Pt(size)
            r.font.color.rgb = SLATE
        else:
            r = p.add_run(b)
            r.font.size = Pt(size)
            r.font.color.rgb = SLATE


def contact_block(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    r = p.add_run('Jonathan Pankratz')
    r.bold = True
    r.font.size = Pt(10)
    r.font.color.rgb = DARK
    r = p.add_run(' · Jopism Solutions Numériques\n')
    r.font.size = Pt(9)
    r.font.color.rgb = SLATE
    r = p.add_run('Courriel : info@jopism.com   |   Web : digital.jopism.com   |   Démo : manchester.jopism.com\n')
    r.font.size = Pt(8.5)
    r.font.bold = True
    r.font.color.rgb = GOLD
    r = p.add_run('Offre sans engagement : ')
    r.bold = True
    r.font.size = Pt(8.5)
    r = p.add_run('Disponible pour une courte présentation de 10 minutes (sur place au pub à Chelsea ou par appel vidéo) '
                  'pour vous montrer la démonstration en direct sur votre téléphone et répondre à vos questions.')
    r.font.size = Pt(8.5)
    r.font.color.rgb = SLATE


CONSTATS = [
    ('Le « pub sportif » est invisible', 'Votre slogan est « un pub sportif proposant une cuisine gourmande », '
     'mais le site ne parle ni de matchs, ni d’écrans, ni d’événements.'),
    ('Aucun appel à l’action', 'Pas de bouton réservation, pas d’appel en un clic, pas de carte Google. '
     'Les heures d’ouverture sont cachées sur la page Contact (et le mercredi n’y figure pas).'),
    ('Page d’accueil quasi vide', 'Un seul paragraphe et 4 photos. Aucun plat vedette, aucun avis client, aucun fil Instagram.'),
    ('Cartes-cadeaux inachevées', 'Page en français seulement, avec des adresses de démonstration Squarespace '
     '(« golden-mist-cup », « earth-sky-planter »...) visibles par les clients.'),
    ('Référencement négligé', 'Descriptions de pages vides, favicon Squarespace par défaut, aucune donnée structurée '
     'pour Google Maps, images de 1 à 2 Mo qui ralentissent le mobile.'),
]

VOISIN = [
    ('Réservation en ligne', 'Système Libro intégré, réservations en 2 clics.'),
    ('Commande à emporter', 'Bouton « Commandez pour emporter » dès l’arrivée sur la page.'),
    ('Offres hebdomadaires', 'Mardi vin rosé, mercredi nachos + bières, jeudi pichet de Spritz.'),
    ('Événements publiés', 'Open mic, soirées jazz, party du jour de l’An — avec visuels.'),
    ('Photos professionnelles', 'Galerie complète qui donne envie d’y être.'),
]

DEMO_POINTS = [
    ('Bilingue instantané', 'FR/EN en un clic, mémorisé pour chaque visiteur — fidèle au contenu actuel de votre site.'),
    ('Conversion dès l’accueil', 'Heures en direct, appel en un clic, menu en avant, carte Google intégrée.'),
    ('Les incontournables', 'Smashdown Manch, burger Manchester, poutine Pogo Bacon, ailes « Widow Maker » — vrais plats, vrais prix.'),
    ('Bières d’ici', 'Section dédiée aux fûts Chelsea & Co, votre vrai différenciateur local.'),
    ('Soirs de match', 'Section prête à recevoir votre programmation sportive et vos spéciaux de match.'),
    ('Référencement local', 'Données structurées Google (Schema.org), descriptions soignées, images optimisées, favicon à votre logo.'),
]

COMPARATIF = [
    ('Réservation / appel en un clic', 'Absent', 'Inclus', 'Libro en ligne'),
    ('Heures visibles dès l’accueil', 'Non (page Contact)', 'Oui, avec état « ouvert »', 'Oui'),
    ('Section sports / événements', 'Absente', 'Incluse', 'Événements publiés'),
    ('Bilingue FR/EN', 'Oui (2 sites parallèles)', 'Oui (instantané, 1 page)', 'Non (FR surtout)'),
    ('Menu en ligne', 'Oui (texte)', 'Plats vedettes + menu complet', 'Oui'),
    ('Cartes-cadeaux', 'FR seulement, liens de démo', 'Mises en avant, bilingues', 'Non'),
    ('Référencement local (Schema, meta)', 'Vide / par défaut', 'Inclus', 'Partiel'),
    ('Coût mensuel de la plateforme', 'Abonnement Squarespace', 'Frais minimes, comptes à votre nom', '—'),
]

OFFRE = [
    ('Conception & migration : 0 $', 'Site complet livré, offert pour soutenir un commerce apprécié de la communauté de Chelsea.'),
    ('Vos comptes, votre propriété', 'Le domaine et l’hébergement restent au nom du Manchester — vous en gardez le contrôle '
     'et payez vos frais directement (hébergement moderne à coût minime, domaine que vous payez déjà).'),
    ('Configuration et gestion incluses', 'Je mets tout en place et m’occupe de la technique pour vous.'),
    ('Mises à jour gratuites 6 mois', 'Menus, heures, événements — sans aucun engagement.'),
    ('Votre abonnement Squarespace', 'Avec la boutique de cartes-cadeaux, vous payez probablement 400 $ et plus par année '
     '(à valider sur votre facture). Nous choisirons ensemble comment continuer à offrir les cartes-cadeaux avant toute annulation.'),
]

ETAPES = [
    'Présentation de 10 minutes de la démonstration, sur place ou par vidéo.',
    'Confirmer les heures du mercredi et la programmation sportive à afficher.',
    'Rassembler vos photos (ou planifier une courte séance photo plats & ambiance).',
    'Mise en ligne sur votre domaine, transition sans interruption.',
]

# ==========================================
# 1. Full proposal
# ==========================================
doc = docx.Document()
for s in doc.sections:
    s.top_margin = Inches(0.5)
    s.bottom_margin = Inches(0.5)
    s.left_margin = Inches(0.6)
    s.right_margin = Inches(0.6)

head(doc, 'PROPOSITION DE REFONTE WEB',
     'Bistro-Pub Manchester',
     '474 Québec Rte 105, Chelsea (Québec)  |  Démonstration en ligne : ' + DEMO_URL)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(8)
r = p.add_run('Le Manchester est le pub sportif de Chelsea — mais son site web ne le dit à personne. '
              'Pendant ce temps, le voisin que votre histoire mentionne en souriant, le Pub Chelsea, offre '
              'réservations en ligne, commandes à emporter, offres hebdomadaires et événements. '
              'Voici une proposition concrète, avec une démonstration déjà en ligne, pour reprendre l’avantage.')
r.font.size = Pt(10)
r.font.color.rgb = SLATE
r.italic = True

section(doc, '1. Constats sur le site actuel (bistropubmanchester.com)')
bullets(doc, CONSTATS)

section(doc, '2. Ce que le voisin offre déjà en ligne (Pub Chelsea / Square Old Chelsea)')
bullets(doc, VOISIN)

section(doc, '3. La démonstration — déjà en ligne : ' + DEMO_URL)
p = doc.add_paragraph()
r = p.add_run('Construite uniquement à partir du contenu réel de votre site : votre histoire, vos mots, vos plats, vos prix, vos photos.')
r.font.size = Pt(9.5)
r.font.color.rgb = SLATE
bullets(doc, DEMO_POINTS)

section(doc, '4. Comparatif')
t = doc.add_table(rows=1, cols=4)
t.alignment = WD_TABLE_ALIGNMENT.CENTER
t.style = 'Table Grid'
hdr = t.rows[0].cells
for i, txt in enumerate(['', 'Site actuel', 'Démonstration proposée', 'Pub Chelsea (voisin)']):
    para = hdr[i].paragraphs[0]
    r = para.add_run(txt)
    r.bold = True
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    set_cell_background(hdr[i], '1E3A28')
for row in COMPARATIF:
    cells = t.add_row().cells
    for i, txt in enumerate(row):
        r = cells[i].paragraphs[0].add_run(txt)
        r.font.size = Pt(8.5)
        if i == 0:
            r.bold = True
            r.font.color.rgb = DARK
        elif i == 2:
            r.font.color.rgb = GREEN
            r.bold = True
        else:
            r.font.color.rgb = SLATE

section(doc, '5. Ce que ça coûte')
bullets(doc, OFFRE)

section(doc, '6. Prochaines étapes')
bullets(doc, [(f'Étape {i+1}', e) for i, e in enumerate(ETAPES)])

contact_block(doc)
doc.save('Proposition-Refonte-Manchester.docx')
print('OK Proposition-Refonte-Manchester.docx')

# ==========================================
# 2. One-page executive summary
# ==========================================
doc2 = docx.Document()
for s in doc2.sections:
    s.top_margin = Inches(0.4)
    s.bottom_margin = Inches(0.4)
    s.left_margin = Inches(0.5)
    s.right_margin = Inches(0.5)

head(doc2, 'FICHE SYNTHÈSE & COMPARATIF EXÉCUTIF',
     'Bistro-Pub Manchester',
     'Chelsea (Québec)  |  Démonstration en ligne : ' + DEMO_URL)

t = doc2.add_table(rows=1, cols=3)
t.alignment = WD_TABLE_ALIGNMENT.CENTER
t.style = 'Table Grid'
cols = [
    ('AUJOURD’HUI', [
        'Slogan « pub sportif » invisible sur le site',
        'Aucun bouton réservation ni appel en un clic',
        'Heures cachées (mercredi manquant)',
        'Cartes-cadeaux FR seulement, liens de démo',
        'SEO vide : descriptions, favicon, données Google',
    ]),
    ('LA DÉMONSTRATION', [
        'Bilingue FR/EN instantané, mobile d’abord',
        'Heures + appel en un clic dès l’accueil',
        'Plats vedettes avec vrais prix, bières Chelsea & Co',
        'Section « Soirs de match » prête à remplir',
        'Référencement local complet (Schema.org)',
    ]),
    ('L’OFFRE', [
        'Conception & migration : 0 $',
        'Domaine et hébergement à votre nom — vous en restez propriétaire',
        'Configuration et gestion incluses',
        'Mises à jour gratuites 6 mois, sans engagement',
        'Économie possible : abonnement Squarespace (~400 $+/an, à valider)',
    ]),
]
hdr = t.rows[0].cells
row = t.add_row().cells
for i, (title, items) in enumerate(cols):
    para = hdr[i].paragraphs[0]
    r = para.add_run(title)
    r.bold = True
    r.font.size = Pt(9.5)
    r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    set_cell_background(hdr[i], '1E3A28' if i != 2 else 'B48A3C')
    cell = row[i]
    first = True
    for item in items:
        para = cell.paragraphs[0] if first else cell.add_paragraph()
        first = False
        r = para.add_run('• ' + item)
        r.font.size = Pt(8.5)
        r.font.color.rgb = SLATE

p = doc2.add_paragraph()
p.paragraph_format.space_before = Pt(10)
r = p.add_run('Pendant ce temps chez le voisin : ')
r.bold = True
r.font.size = Pt(9)
r.font.color.rgb = DARK
r = p.add_run('le Pub Chelsea offre déjà réservation en ligne, commande à emporter, offres hebdomadaires et événements publiés. '
              'Le Manchester a une meilleure histoire à raconter — il lui faut simplement la vitrine pour le faire.')
r.font.size = Pt(9)
r.font.color.rgb = SLATE

contact_block(doc2)
doc2.save('Proposition-Sommaire-Comparatif.docx')
print('OK Proposition-Sommaire-Comparatif.docx')

# ==========================================
# 3. PPTX deck (16:9)
# ==========================================
prs = Presentation()
prs.slide_width = PInches(13.333)
prs.slide_height = PInches(7.5)
BLANK = prs.slide_layouts[6]

PGREEN_DEEP = PRGB(0x15, 0x29, 0x1D)
PGREEN = PRGB(0x1E, 0x3A, 0x28)
PGOLD = PRGB(0xC9, 0xA3, 0x56)
PCREAM = PRGB(0xF3, 0xEA, 0xD9)
PCREAM_DIM = PRGB(0xD8, 0xCC, 0xB4)


def slide_bg(slide, color=PGREEN_DEEP):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color


def tx(slide, left, top, width, height, text, size, color=PCREAM, bold=False, align=PP_ALIGN.LEFT, font='Segoe UI'):
    box = slide.shapes.add_textbox(PInches(left), PInches(top), PInches(width), PInches(height))
    tf = box.text_frame
    tf.word_wrap = True
    lines = text.split('\n')
    for i, line in enumerate(lines):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        r = para.add_run()
        r.text = line
        r.font.size = PPt(size)
        r.font.bold = bold
        r.font.color.rgb = color
        r.font.name = font
    return box


def bullet_slide(title, items, kicker=None):
    s = prs.slides.add_slide(BLANK)
    slide_bg(s)
    if kicker:
        tx(s, 0.7, 0.45, 12, 0.4, kicker, 13, PGOLD, bold=True)
    tx(s, 0.7, 0.85, 12, 1.0, title, 38, PCREAM, bold=True)
    box = s.shapes.add_textbox(PInches(0.7), PInches(2.1), PInches(11.9), PInches(4.9))
    tf = box.text_frame
    tf.word_wrap = True
    for i, (b_title, b_text) in enumerate(items):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.space_after = PPt(14)
        r = para.add_run()
        r.text = '■  ' + b_title + '  '
        r.font.size = PPt(18)
        r.font.bold = True
        r.font.color.rgb = PGOLD
        r2 = para.add_run()
        r2.text = b_text
        r2.font.size = PPt(16)
        r2.font.color.rgb = PCREAM_DIM
    return s


# Slide 1 — Title
s = prs.slides.add_slide(BLANK)
slide_bg(s)
tx(s, 0.9, 2.2, 11.5, 0.5, 'PROPOSITION DE REFONTE WEB', 16, PGOLD, bold=True)
tx(s, 0.9, 2.7, 11.5, 1.6, 'Bistro-Pub Manchester', 60, PCREAM, bold=True)
tx(s, 0.9, 4.2, 11.5, 0.6, 'Un pub sportif proposant une cuisine gourmande — enfin visible en ligne.', 20, PCREAM_DIM)
tx(s, 0.9, 5.6, 11.5, 0.5, 'Démonstration en direct :  ' + DEMO_URL, 18, PGOLD, bold=True)
tx(s, 0.9, 6.7, 11.5, 0.4, 'Jonathan Pankratz · Jopism Solutions Numériques · info@jopism.com', 12, PCREAM_DIM)

# Slide 2 — Constats
bullet_slide('Le site actuel ne raconte pas votre histoire',
             [(c[0], c[1]) for c in CONSTATS], 'CONSTATS — BISTROPUBMANCHESTER.COM')

# Slide 3 — Le voisin
s = bullet_slide('Pendant ce temps, chez le voisin...',
                 [(v[0], v[1]) for v in VOISIN], 'PUB CHELSEA · SQUARE OLD CHELSEA')
tx(s, 0.7, 6.8, 12, 0.5, 'Votre histoire dit « concurrencer amicalement ». En ligne, la partie est à sens unique — pour l’instant.',
   14, PGOLD, bold=True)

# Slide 4 — La démonstration
bullet_slide('La démonstration — déjà en ligne',
             [(d[0], d[1]) for d in DEMO_POINTS], 'MANCHESTER.JOPISM.COM')

# Slide 5 — Comparatif table
s = prs.slides.add_slide(BLANK)
slide_bg(s)
tx(s, 0.7, 0.45, 12, 0.4, 'COMPARATIF', 13, PGOLD, bold=True)
tx(s, 0.7, 0.85, 12, 0.9, 'Trois vitrines, un coup d’œil', 38, PCREAM, bold=True)
rows, cols_n = len(COMPARATIF) + 1, 4
table_shape = s.shapes.add_table(rows, cols_n, PInches(0.7), PInches(2.0), PInches(12.0), PInches(4.9))
table = table_shape.table
table.columns[0].width = PInches(4.2)
table.columns[1].width = PInches(2.6)
table.columns[2].width = PInches(2.9)
table.columns[3].width = PInches(2.3)
headers = ['', 'Site actuel', 'Démonstration', 'Pub Chelsea']
for j, htxt in enumerate(headers):
    c = table.cell(0, j)
    c.fill.solid()
    c.fill.fore_color.rgb = PGREEN
    para = c.text_frame.paragraphs[0]
    r = para.add_run()
    r.text = htxt
    r.font.size = PPt(13)
    r.font.bold = True
    r.font.color.rgb = PGOLD
for i, row in enumerate(COMPARATIF, start=1):
    for j, val in enumerate(row):
        c = table.cell(i, j)
        c.fill.solid()
        c.fill.fore_color.rgb = PGREEN_DEEP if i % 2 else PGREEN
        para = c.text_frame.paragraphs[0]
        r = para.add_run()
        r.text = val
        r.font.size = PPt(11)
        r.font.color.rgb = PCREAM if j != 2 else PGOLD
        r.font.bold = (j == 0 or j == 2)

# Slide 6 — Offre
s = bullet_slide('Ce que ça coûte', [(o[0], o[1]) for o in OFFRE], 'L’OFFRE')

# Slide 7 — Étapes + contact
s = prs.slides.add_slide(BLANK)
slide_bg(s)
tx(s, 0.7, 0.45, 12, 0.4, 'PROCHAINES ÉTAPES', 13, PGOLD, bold=True)
tx(s, 0.7, 0.85, 12, 0.9, 'On commence quand vous voulez', 38, PCREAM, bold=True)
box = s.shapes.add_textbox(PInches(0.7), PInches(2.1), PInches(11.9), PInches(3.4))
tf = box.text_frame
tf.word_wrap = True
for i, e in enumerate(ETAPES):
    para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
    para.space_after = PPt(12)
    r = para.add_run()
    r.text = f'{i+1}.  '
    r.font.size = PPt(20)
    r.font.bold = True
    r.font.color.rgb = PGOLD
    r2 = para.add_run()
    r2.text = e
    r2.font.size = PPt(18)
    r2.font.color.rgb = PCREAM_DIM
tx(s, 0.7, 5.9, 12, 0.5, 'Jonathan Pankratz · Jopism Solutions Numériques', 18, PCREAM, bold=True)
tx(s, 0.7, 6.4, 12, 0.5, 'info@jopism.com  ·  digital.jopism.com  ·  Démo : ' + DEMO_URL, 15, PGOLD)

prs.save('Presentation-Manchester.pptx')
print('OK Presentation-Manchester.pptx')
