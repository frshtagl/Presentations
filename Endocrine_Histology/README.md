# Endocrine Histology — PowerPoint project

A comprehensive, source-based endocrine histology lecture prepared from the two supplied textbook chapters.

## Project files

- `Endocrine_Histology.md` — editable Pandoc Markdown slide source, including speaker-note blocks.
- `Endocrine_Histology_Master_Prompt.md` — reusable master prompt and source/design rules.
- `build_pptx.py` — Pandoc build and Open XML styling script; does **not** use python-pptx.
- `build.sh` — one-command build entry point.
- `requirements.txt` — Python dependency for the Open XML post-processing step.
- `assets/` — textbook figures referenced by the Markdown (see `assets/README.md`).
- `reference_4x3.pptx` — Pandoc reference presentation theme (required for exact 4:3 layout).

## Rebuild

Requirements: Pandoc, Python 3, and the Python package in `requirements.txt`.

1. Place the 20 image files referenced by the Markdown in `assets/`.
2. Place `reference_4x3.pptx` in this folder.
3. Run:

   ```bash
   python3 -m pip install -r requirements.txt
   chmod +x build.sh
   ./build.sh
   ```

The build uses Markdown → Pandoc → PPTX and then applies the dark-maroon (#800000) emphasis to bold body runs by editing the PPTX Open XML package. It does not use python-pptx.

## Sources and image provenance

Primary sources:
- Chapter 20, “Endocrine Glands,” printed pages 413–438.
- Chapter 21, “Endocrine Organs,” printed pages 742–789.

The figures used in the lecture were extracted from those two supplied PDFs. Image-slide speaker notes record figure/plate identification, source page, legend summary, stain/preparation and magnification where stated, label explanations, and the histological takeaway. The source PDFs themselves are not included in this repository.

## Presentation specifications

- 4:3 slide format.
- Black slide titles; important bold body terms highlighted in #800000.
- No header, footer, page number, or decorative rule.
- Speaker notes retained through Pandoc fenced-div notes.
- No generated or invented histology diagrams.

## Current repository upload note

The editable Markdown, master prompt, and regeneration instructions are committed here. The 33 MB PPTX and image assets are not yet in this repository because the connected GitHub file-writing interface supports text-file commits but does not provide a direct local-binary upload path for these files. They remain available in the ChatGPT conversation attachments/source bundle for manual upload or a later binary-capable transfer.
