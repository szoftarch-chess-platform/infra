#!/usr/bin/env python3
"""
Oldalszámozó szkript PDF dokumentumokhoz (pl. system-design.pdf).

Használat:
    python add-page-numbers.py [bemeneti_pdf] [kimeneti_pdf] [opciók]

Példák:
    python add-page-numbers.py
    python add-page-numbers.py ../docs/system-design.pdf ../docs/system-design-számozott.pdf
    python add-page-numbers.py --format "{page} / {total}" --align center

Függőség:
    pip install pymupdf
"""

import sys
import os
import argparse
import shutil
from pathlib import Path

def add_page_numbers(
    input_path: str,
    output_path: str = None,
    skip_pages: int = 1,
    start_number: int = 2,
    number_format: str = "{page}",
    align: str = "center",
    fontsize: float = 9.0,
    bottom_margin_mm: float = 12.0,
    side_margin_mm: float = 15.0,
    color_rgb: tuple = (0.34, 0.38, 0.42),  # #57606a diszkrét szürke
):
    try:
        import pymupdf as fitz
    except ImportError:
        print("\n[HIBA] A 'pymupdf' csomag nincs telepítve.")
        print("Telepítéshez futtasd:")
        print("    pip install pymupdf\n")
        sys.exit(1)

    in_file = Path(input_path).resolve()
    if not in_file.exists():
        print(f"[HIBA] A megadott bemeneti PDF nem található: {in_file}")
        sys.exit(1)

    if output_path is None or Path(output_path).resolve() == in_file:
        output_file = in_file
        # Biztonsági másolat készítése felülírás előtt
        backup_file = in_file.with_suffix(".pdf.bak")
        shutil.copy2(in_file, backup_file)
        print(f"[INFO] Biztonsági mentés létrehozva: {backup_file.name}")
    else:
        output_file = Path(output_path).resolve()

    # Ideiglenes fájlba mentünk, hogy elkerüljük az írási zárolást felülíráskor
    temp_output = output_file.with_name(f"_temp_{output_file.name}")

    doc = fitz.open(in_file)
    total_pages = len(doc)
    print(f"[INFO] PDF megnyitva ({total_pages} oldal): {in_file.name}")

    mm_to_pts = 72.0 / 25.4
    bottom_margin = bottom_margin_mm * mm_to_pts
    side_margin = side_margin_mm * mm_to_pts

    numbered_count = 0
    current_num = start_number

    for idx in range(skip_pages, total_pages):
        page = doc[idx]
        rect = page.rect

        text = number_format.format(
            page=current_num,
            total=total_pages,
            content_page=idx - skip_pages + 1,
            content_total=total_pages - skip_pages
        )

        # Szöveg szélességének megbecsülése az igazításhoz
        text_width = fitz.get_text_length(text, fontname="helv", fontsize=fontsize)
        y = rect.height - bottom_margin

        if align == "center":
            x = (rect.width - text_width) / 2.0
        elif align == "left":
            x = side_margin
        else:  # right
            x = rect.width - side_margin - text_width

        page.insert_text(
            fitz.Point(x, y),
            text,
            fontname="helv",
            fontsize=fontsize,
            color=color_rgb,
        )
        numbered_count += 1
        current_num += 1

    doc.save(temp_output)
    doc.close()

    # Cseréljük le a célfájlt a kész ideiglenes fájlra
    if output_file.exists():
        output_file.unlink()
    temp_output.rename(output_file)

    print(f"[SIKER] {numbered_count} oldal sikeresen megszámozva!")
    print(f"[SIKER] Mentve ide: {output_file}\n")


def main():
    script_dir = Path(__file__).resolve().parent
    default_input = (script_dir.parent / "docs" / "system-design.pdf").resolve()

    parser = argparse.ArgumentParser(description="Oldalszámok bélyegzése meglévő PDF dokumentumra.")
    parser.add_argument("input", nargs="?", default=str(default_input), help="Bemeneti PDF fájl útvonala")
    parser.add_argument("output", nargs="?", default=None, help="Kimeneti PDF fájl útvonala (ha üres, helyben felülír)")
    parser.add_argument("--skip", type=int, default=1, help="Kihagyandó kezdő oldalak száma, pl. címlap (alapértelmezés: 1)")
    parser.add_argument("--start", type=int, default=2, help="Kezdő oldalszám az első számozott oldalon (alapértelmezés: 2)")
    parser.add_argument("--format", default="{page}", help="Szövegformátum: '{page}' vagy '{page} / {total}' (alapértelmezés: '{page}')")
    parser.add_argument("--align", choices=["left", "center", "right"], default="center", help="Vízszintes igazítás (alapértelmezés: center)")
    parser.add_argument("--bottom", type=float, default=12.0, help="Alsó margó milliméterben (alapértelmezés: 12.0)")

    args = parser.parse_args()

    add_page_numbers(
        input_path=args.input,
        output_path=args.output,
        skip_pages=args.skip,
        start_number=args.start,
        number_format=args.format,
        align=args.align,
        bottom_margin_mm=args.bottom,
    )

if __name__ == "__main__":
    main()
