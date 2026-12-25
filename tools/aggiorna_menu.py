#!/usr/bin/env python3
"""Riscrive in index.html il menu statico (per Google) partendo da menu.json.
Uso, dopo ogni modifica a menu.json:  python3 tools/aggiorna_menu.py"""
import json, re
from html import escape as e
from pathlib import Path

R = Path(__file__).resolve().parent.parent
dati = json.loads((R / 'menu.json').read_text(encoding='utf-8'))
cats = dati['categorie']
iniziale = dati.get('apri_su', cats[0]['id'])
tabs = body = ''
for c in cats:
    a = ' active' if c['id'] == iniziale else ''
    tabs += f'<button class="menu-tab{a}" data-category="{c["id"]}">{e(c["nome"])}</button>'
    body += f'\n<div class="menu-category{a}" id="{c["id"]}"><div class="menu-grid">'
    for p in c['piatti']:
        body += '\n<article class="menu-item' + ('' if p.get('immagine') else ' menu-item--testo') + '">'
        if p.get('immagine'):
            body += f'<div class="menu-item-image"><img src="assets/images/menu/{p["immagine"]}" alt="{e(p["nome"])}" loading="lazy"></div>'
        prezzo = p.get('nota_prezzo') or '€' + p['prezzo']
        body += f'<div class="menu-item-content"><div class="menu-item-header"><h3>{e(p["nome"])}</h3><span class="menu-item-price">{prezzo}</span></div>'
        if p.get('descrizione'):
            body += f'<p class="menu-item-desc">{e(p["descrizione"])}</p>'
        for b in p.get('badge', []):
            k = ' menu-item-badge--signature' if b == 'Premiato' or b.startswith('Finalista') else ''
            body += f'<span class="menu-item-badge{k}">{e(b)}</span>'
        body += '</div></article>'
    body += '\n</div>' + (f'<p class="menu-category-nota">{e(c["nota"])}</p>' if c.get('nota') else '') + '</div>'
f = R / 'index.html'
s = f.read_text(encoding='utf-8')
new = f'<!-- MENU:INIZIO -->\n<div class="menu-tabs">{tabs}</div>\n<div class="menu-content">{body}\n</div>\n<!-- MENU:FINE -->'
s, n = re.subn(r'<!-- MENU:INIZIO -->.*?<!-- MENU:FINE -->', lambda m: new, s, flags=re.S)
assert n == 1, 'segnaposto MENU non trovato in index.html'
f.write_text(s, encoding='utf-8')
