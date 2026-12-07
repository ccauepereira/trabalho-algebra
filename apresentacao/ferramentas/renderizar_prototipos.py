#!/usr/bin/env python3
"""Render exported decks to PDF and one PNG per page with LibreOffice."""
from __future__ import annotations

import subprocess
from pathlib import Path

HERE=Path(__file__).resolve().parents[1]
DECKS=("A_editorial_classico","B_atlas_matematico","C_editorial_computacional")
OUT=HERE/"validacao"/"slides"
OUT.mkdir(parents=True,exist_ok=True)
for deck in DECKS:
    project=HERE/"prototipos"/deck
    pptx=project/"exports"/f"prototipo_{deck}.pptx"
    pdf=pptx.with_suffix(".pdf")
    profile=Path("/tmp")/f"lo-profile-s0-{deck}"
    cmd=["libreoffice","--headless",f"-env:UserInstallation=file://{profile}","--convert-to","pdf","--outdir",str(pptx.parent),str(pptx)]
    result=subprocess.run(cmd,capture_output=True,text=True,check=True)
    if not pdf.is_file(): raise RuntimeError(f"LibreOffice não criou {pdf}: {result.stdout} {result.stderr}")
    prefix=OUT/deck[:1]
    subprocess.run(["pdftoppm","-png","-r","120",str(pdf),str(prefix)],check=True,capture_output=True)
    pages=sorted(OUT.glob(f"{deck[:1]}-*.png"))
    if len(pages)!=6: raise RuntimeError(f"Esperadas seis páginas de {deck}; encontradas {len(pages)}")
    print(f"{deck}: PDF {pdf.name}; {len(pages)} PNGs; {result.stdout.strip()}")
