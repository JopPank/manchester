# -*- coding: utf-8 -*-
"""Parses the scraped Squarespace menu pages (FR + EN) and injects a bilingual
accordion menu (details/summary) into index.html, replacing the menu-grid section."""
import re
import html as H

CLEAN = dict.fromkeys(map(ord, '\u200e\u200f\u00ad'), None)


def parse_menu(path):
    raw = open(path, encoding='utf-8').read()
    sections = []
    for sec_m in re.finditer(r'<div class="menu-section">(.*?)(?=<div class="menu-section">|</div>\s*</div>\s*</section>)', raw, re.S):
        block = sec_m.group(1)
        t = re.search(r'<div class="menu-section-title">(.*?)</div>', block, re.S)
        if not t:
            continue
        title = H.unescape(re.sub(r'<[^>]+>', '', t.group(1))).translate(CLEAN).strip()
        items = []
        for it in re.finditer(r'<div class="menu-item">(.*?)</div>\s*(?=<div class="menu-item">|$)', block, re.S):
            ib = it.group(1)
            name_m = re.search(r'<div class="menu-item-title">(.*?)</div>', ib, re.S)
            if not name_m:
                continue
            name = H.unescape(re.sub(r'<[^>]+>', '', name_m.group(1))).translate(CLEAN).strip()
            price_m = re.search(r'<span class="menu-item-price-top">(.*?)<div class="menu-item-title">', ib, re.S)
            price = ''
            if price_m:
                price = H.unescape(re.sub(r'<[^>]+>', '', price_m.group(1))).translate(CLEAN)
                price = re.sub(r'\s+', ' ', price).replace('$', '').strip()
                if price in ('+', '-'):
                    price = ''
            desc_m = re.search(r'<div class="menu-item-description">(.*?)</div>', ib, re.S)
            desc = ''
            if desc_m:
                desc = H.unescape(re.sub(r'<[^>]+>', '', desc_m.group(1))).translate(CLEAN)
                desc = re.sub(r'\s+', ' ', desc).strip()
                if desc == '-':
                    desc = ''
            if name:
                items.append((name, price, desc))
        # subsection note: text right after the section title (e.g. "Small or Regular")
        note_m = re.search(r'menu-section-header.*?</div>\s*</div>\s*<div class="menu-items">\s*<div class="menu-item-description">(.*?)</div>', block, re.S)
        if items or title:
            sections.append({'title': title, 'items': items})
    return sections


def esc(s):
    return H.escape(s, quote=False)


def render(sections, lang):
    groups = {
        'fr': {
            'COCKTAILS & SPRITZ': ('COCKTAILS', 'SPRITZ'),
            'BIÈRES': ('BIÈRES EN FÛT / BEERS ON TAP', 'BIÈRES ET CANETTES', 'SEAUX'),
            'VINS & SANGRIA': ('VINS ROUGES', 'VINS BLANCS', 'SANGRIA'),
        },
        'en': {
            'COCKTAILS & SPRITZ': ('COCKTAILS', 'SPRITZ'),
            'BEER': ('DRAFT BEERS', 'BOTTLES & CANS', 'buckets'),
            'WINE & SANGRIA': ('red wine', 'WHITE WINE', 'SANGRIA (1L)'),
        },
    }
    group_for = {
        title: group for group, titles in groups[lang].items() for title in titles
    }
    out = []
    current_group = None
    for i, sec in enumerate(sections):
        if not sec['items']:
            continue
        group = group_for.get(sec['title'])
        if group is None or group != current_group:
            if current_group is not None:
                out.append('      </details>')
            open_attr = ' open' if i == 0 else ''
            out.append(f'      <details class="menu-acc"{open_attr}>')
            out.append(f'        <summary>{esc(group or sec["title"])}<span class="acc-icon" aria-hidden="true"></span></summary>')
        if group is not None:
            out.append(f'        <h3 class="menu-acc-heading">{esc(sec["title"])}</h3>')
        out.append('        <ul class="menu-acc-items">')
        for name, price, desc in sec['items']:
            out.append('          <li>')
            price_html = f'<span class="mi-price">{esc(price)}&nbsp;$</span>' if price else ''
            out.append(f'            <div class="mi-head"><span class="mi-name">{esc(name)}</span><span class="mi-dots"></span>{price_html}</div>')
            if desc:
                out.append(f'            <p class="mi-desc">{esc(desc)}</p>')
            out.append('          </li>')
        out.append('        </ul>')
        if group is None:
            out.append('      </details>')
        current_group = group
    if current_group is not None:
        out.append('      </details>')
    return '\n'.join(out)


fr = parse_menu('audit/pages/fr-menu.html')
en = parse_menu('audit/pages/en-menu.html')
print('FR sections:', len(fr), '| items:', sum(len(s['items']) for s in fr))
print('EN sections:', len(en), '| items:', sum(len(s['items']) for s in en))

menu_html = (
    '<div class="menu-accordions">\n'
    '    <div class="lang fr">\n' + render(fr, 'fr') + '\n    </div>\n'
    '    <div class="lang en">\n' + render(en, 'en') + '\n    </div>\n'
    '  </div>\n'
    '</section>'
)

idx = open('index.html', encoding='utf-8').read()
new_idx, n = re.subn(r'<div class="menu-grid">.*?</section>', menu_html, idx, count=1, flags=re.S)
if n != 1:
    # already converted: replace existing accordions block
    new_idx, n = re.subn(r'<div class="menu-accordions">.*?</section>', menu_html, idx, count=1, flags=re.S)
assert n == 1, 'menu block not found in index.html'
open('index.html', 'w', encoding='utf-8').write(new_idx)
print('index.html updated')
