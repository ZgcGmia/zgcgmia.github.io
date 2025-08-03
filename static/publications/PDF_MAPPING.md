# PDF File Mapping for Publications

This file maps publication directories to their corresponding PDF filenames.

## Current Publications and Suggested PDF Filenames

| Publication Directory | Suggested PDF Filename | Status |
|----------------------|------------------------|--------|
| `lossy-compression-2020` | `lossy-compression-2020.pdf` | ⏳ Pending |
| `masked-molecule-modeling-2022` | `masked-molecule-modeling-2022.pdf` | ⏳ Pending |
| `mattersim-2024` | `mattersim-2024.pdf` | ⏳ Pending |
| `molecular-equilibrium-2024` | `molecular-equilibrium-2024.pdf` | ⏳ Pending |
| `molecule-generation-2023` | `molecule-generation-2023.pdf` | ⏳ Pending |
| `naturelm-2025` | `naturelm-2025.pdf` | ⏳ Pending |
| `neural-networks-programs-2021` | `neural-networks-programs-2021.pdf` | ⏳ Pending |
| `no-free-lunch-2025` | `no-free-lunch-2025.pdf` | ⏳ Pending |
| `physical-consistency-2024` | `physical-consistency-2024.pdf` | ⏳ Pending |
| `pi-sgd-2018` | `pi-sgd-2018.pdf` | ⏳ Pending |
| `protein-equilibrium-2025` | `protein-equilibrium-2025.pdf` | ⏳ Pending |
| `quantized-gbdt-2022` | `quantized-gbdt-2022.pdf` | ⏳ Pending |
| `redchronos-2025` | `redchronos-2025.pdf` | ⏳ Pending |
| `rl-trade-execution-2023` | `rl-trade-execution-2023.pdf` | ⏳ Pending |
| `sparse-autoencoders-2025` | `sparse-autoencoders-2025.pdf` | ⏳ Pending |
| `textual-embeddings-misuse-2025` | `textual-embeddings-misuse-2025.pdf` | ⏳ Pending |
| `transformer-limitations-2022` | `transformer-limitations-2022.pdf` | ⏳ Pending |
| `transformer-molecular-2022` | `transformer-molecular-2022.pdf` | ⏳ Pending |
| `transformers-graph-2021` | `transformers-graph-2021.pdf` | ⏳ Pending |

## Instructions for Adding PDFs

1. **Download PDF files** and rename them according to the suggested filenames above
2. **Place PDF files** in the `/static/publications/` directory
3. **Update publication front matter** in each publication's `index.md` file:

```yaml
---
# ... existing front matter ...
pdf_file: "filename.pdf"  # Add this line with the PDF filename
pdf_available: true       # Add this line to enable PDF functionality
---
```

4. **Update status** in this mapping file:
   - ⏳ Pending → ✅ Available
   - Add file size and upload date for reference

## Example Front Matter Update

For `content/publication/naturelm-2025/index.md`:

```yaml
---
title: "Naturelm: Deciphering the language of nature for scientific discovery"
authors: ["Author Name"]
date: "2025-01-01"
# ... other existing fields ...

# Add these lines for PDF functionality:
pdf_file: "naturelm-2025.pdf"
pdf_available: true
---
```

## Notes

- Keep PDF filenames consistent with directory names for easy management
- Ensure PDF files are optimized for web viewing (reasonable file size)
- Test PDF accessibility after uploading
- Consider adding external links for papers also available on arXiv or other platforms
