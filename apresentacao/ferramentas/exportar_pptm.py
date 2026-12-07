#!/usr/bin/env python3
"""Export SVG prototypes through the audited PPT Master native DrawingML API."""
from __future__ import annotations

import json
import sys
from pathlib import Path

SKILL = Path("/tmp/s0-skill-audit/ppt-master/skills/ppt-master")
SCRIPTS = SKILL / "scripts"
sys.path.insert(0, str(SCRIPTS))
from attribution_guard import require_skill_integrity  # noqa: E402
from svg_to_pptx import create_pptx_with_native_svg  # noqa: E402

HERE = Path(__file__).resolve().parents[1]
DECKS = [
    "A_editorial_classico",
    "B_atlas_matematico",
    "C_editorial_computacional",
]

def main() -> None:
    require_skill_integrity()
    for deck in DECKS:
        project = HERE / "prototipos" / deck
        outdir = project / "exports"
        outdir.mkdir(parents=True, exist_ok=True)
        (project / "validation").mkdir(parents=True, exist_ok=True)
        output = outdir / f"prototipo_{deck}.pptx"
        if output.exists():
            raise FileExistsError(f"Preservando export existente: {output}")
        sources = sorted((project / "svg_output").glob("*.svg"))
        animation_config = json.loads((project / "animations.json").read_text(encoding="utf-8"))
        create_pptx_with_native_svg(
            sources,
            output,
            resource_root=project,
            pptx_structure="flat",
            use_native_shapes=True,
            enable_notes=False,
            transition="none",
            animation="none",
            animation_config=animation_config,
            animation_resource_root=project,
            primary_language="pt-BR",
            conversion_trace_path=project / "validation" / "conversao.json",
        )

if __name__ == "__main__":
    main()
