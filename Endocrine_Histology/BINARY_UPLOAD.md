# Upload the binary deck and source assets

The text sources are already committed. The PowerPoint is approximately 33.5 MB, so it exceeds GitHub's 25 MB browser-upload limit. Use Git LFS for the PPTX.

## 1. Download the files from this ChatGPT conversation

Download:
- `Endocrine_Histology.pptx`
- `Endocrine_Histology_Source_Bundle.zip`

Extract the source bundle. It contains the Markdown, master prompt, Pandoc build script, reference PowerPoint theme, and `assets/` folder. The repository already has the current Markdown and master prompt; use the bundle's `reference_4x3.pptx` and `assets/` to complete the regeneration inputs.

## 2. Clone the repository and install Git LFS

```bash
git clone https://github.com/frshtagl/Presentations.git
cd Presentations
git lfs install
```

## 3. Copy the binary files into the project folder

Copy these into `Endocrine_Histology/`:
- `Endocrine_Histology.pptx`
- `reference_4x3.pptx`
- the complete `assets/` directory from the extracted source bundle

The image filenames must remain unchanged because the Markdown references them.

## 4. Commit and push

```bash
git add .gitattributes Endocrine_Histology/
git commit -m "Add endocrine histology PowerPoint and source figures"
git push origin main
```

Git LFS is configured for `*.pptx` and `*.zip`. The individual PNG source figures can be committed as ordinary Git files.

## 5. Verify

After pushing, check that the repository contains:
- `Endocrine_Histology/Endocrine_Histology.pptx`
- `Endocrine_Histology/reference_4x3.pptx`
- all 20 PNGs listed in `Endocrine_Histology/assets/README.md`

Do not upload the original textbook PDFs unless you have separate permission to redistribute them. The slide figures are extracted from those sources; the PDFs themselves are intentionally excluded.
