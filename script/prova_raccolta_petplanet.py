# -*- coding: utf-8 -*-
"""Quinta prova (ramo prova-fonti): la raccolta vera, col suo programma, ma solo con le 22 ricerche nuove del 23 dicembre.
Uso: python script/prova_raccolta.py .   Non tocca dati/giorno né dati/visti.txt: lavora su una copia."""
import glob, os, shutil, subprocess, sys
B = sys.argv[1]; C = '/tmp/copia'
shutil.copytree(B, C, ignore=shutil.ignore_patterns('.git', 'docs'), dirs_exist_ok=True)
def taglia(nome, ultime):
    p = os.path.join(C, 'fonti', nome)
    with open(p, encoding='utf-8-sig', newline='') as f: r = f.read().splitlines(True)
    with open(p, 'w', encoding='utf-8', newline='') as f: f.writelines(r[:1] + (r[-ultime:] if ultime else []))
taglia('ricerche-mondo.csv', 7); taglia('prova-feed.csv', 1); taglia('aziende-novita.csv', 1); taglia('ricerca-interna.csv', 1)
for n in ('ricerche-google-news.csv',): taglia(n, 0)
for p in glob.glob(C + '/dati/giorno/*'): os.remove(p)
subprocess.run([sys.executable, 'script/raccolta_giorno.py', '.', '2026-12-30', '90'], cwd=C, check=True)
shutil.copy(glob.glob(C + '/dati/giorno/*-candidati.json')[0], os.path.join(B, 'dati', 'prova-fonti', 'raccolta-petplanet2.json'))
