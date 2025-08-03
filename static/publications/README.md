# Publications PDF Files

This directory contains PDF files for publications displayed on the ZGC AGI website.

## File Naming Convention

PDF files should be named to match the publication slug for easy reference:

- `tracing-misuse-personalized-textual-embeddings.pdf` - for "Tracing the Misuse of Personalized Textual Embeddings"
- `sparse-autoencoders-reveal-interpretable-structure.pdf` - for "Sparse Autoencoders Reveal Interpretable Structure"
- `scalable-emulation-protein-equilibrium-ensembles.pdf` - for "Scalable emulation of protein equilibrium ensembles"
- `redchronos-large-language-model-log-analysis.pdf` - for "RedChronos: A Large Language Model-Based Log Analysis System"
- `no-free-lunch-rethinking-internal-feedback.pdf` - for "No Free Lunch: Rethinking Internal Feedback for LLM Reasoning"
- `naturelm-deciphering-language-nature-scientific-discovery.pdf` - for "Naturelm: Deciphering the language of nature for scientific discovery"

## Integration with Hugo

To link a PDF file to a publication:

1. Add the PDF file to this directory
2. Update the publication's front matter in `content/publication/[publication-name]/index.md`:

```yaml
---
title: "Publication Title"
# ... other fields ...
pdf_file: "filename.pdf"  # Name of the PDF file in this directory
pdf_available: true       # Set to true when PDF is available
---
```

## Future PDF.js Integration

This structure is prepared for PDF.js integration which will provide:
- In-browser PDF viewing
- Search functionality
- Zoom and navigation controls
- Mobile-friendly interface

## File Size Recommendations

- Keep PDF files under 10MB when possible for better loading performance
- Consider compressing large PDFs while maintaining readability
- For very large files, consider hosting externally and using `external_pdf_url` instead

## Security Notes

- PDF files in this directory will be publicly accessible
- Ensure you have proper rights to distribute these PDFs
- Consider adding watermarks if needed for copyright protection
