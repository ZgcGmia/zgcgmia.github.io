# Publication Template Example for PDF Integration

This file shows how to modify publication templates to support PDF viewing.

## Front Matter Example

```yaml
---
title: "Naturelm: Deciphering the language of nature for scientific discovery"
authors:
- Ziming Liu
- Yixuan Wang
- Jiaxuan You
- Jure Leskovec
date: "2025-01-01T00:00:00Z"
doi: ""

# Publication type.
# Legend: 0 = Uncategorized; 1 = Conference paper; 2 = Journal article;
# 3 = Preprint / Working Paper; 4 = Report; 5 = Book; 6 = Book section;
# 7 = Thesis; 8 = Patent
publication_types: ["3"]

# Publication name and optional abbreviated publication name.
publication: "arXiv"
publication_short: ""

abstract: "Abstract text here..."

# Summary. An optional shortened abstract.
summary: ""

tags: []
categories: []
featured: false

# Custom fields for PDF integration
pdf_file: "naturelm-2025.pdf"        # PDF filename in /static/publications/
pdf_available: true                   # Enable PDF functionality
external_pdf_url: ""                 # Optional: external PDF link (e.g., arXiv)
pdf_size: "2.3 MB"                   # Optional: file size for display
pdf_pages: 15                        # Optional: number of pages

# Links
url_pdf: ""
url_code: ""
url_dataset: ""
url_poster: ""
url_project: ""
url_slides: ""
url_source: ""
url_video: ""

# Featured image
image:
  caption: ""
  focal_point: ""
  preview_only: false

# Associated Projects (optional).
projects: []

# Slides (optional).
slides: ""
---
```

## Template HTML Example

```html
<!-- In layouts/publication/single.html -->
<div class="publication-actions">
  {{ if .Params.pdf_available }}
    {{ if .Params.pdf_file }}
      <!-- PDF.js Viewer Button -->
      <button class="btn btn-primary pdf-viewer-btn" 
              data-pdf-file="{{ .Params.pdf_file }}"
              data-pdf-title="{{ .Title }}">
        <i class="fas fa-file-pdf"></i> View PDF
      </button>
      
      <!-- Direct Download Button -->
      <a href="/static/publications/{{ .Params.pdf_file }}" 
         download="{{ .Params.pdf_file }}" 
         class="btn btn-secondary">
        <i class="fas fa-download"></i> Download
        {{ if .Params.pdf_size }}({{ .Params.pdf_size }}){{ end }}
      </a>
    {{ end }}
    
    {{ if .Params.external_pdf_url }}
      <!-- External PDF Link -->
      <a href="{{ .Params.external_pdf_url }}" 
         target="_blank" 
         class="btn btn-outline-primary">
        <i class="fas fa-external-link-alt"></i> View on arXiv
      </a>
    {{ end }}
  {{ end }}
</div>

<!-- PDF Modal (will be added later with PDF.js) -->
<div id="pdf-modal" class="pdf-modal" style="display: none;">
  <div class="pdf-modal-content">
    <div class="pdf-modal-header">
      <h3 id="pdf-modal-title">PDF Viewer</h3>
      <button class="pdf-modal-close">&times;</button>
    </div>
    <div class="pdf-modal-body">
      <canvas id="pdf-canvas"></canvas>
    </div>
    <div class="pdf-modal-controls">
      <button id="pdf-prev">Previous</button>
      <span id="pdf-page-info">Page 1 of 1</span>
      <button id="pdf-next">Next</button>
      <button id="pdf-zoom-in">Zoom In</button>
      <button id="pdf-zoom-out">Zoom Out</button>
    </div>
  </div>
</div>
```

## CSS Example

```css
/* PDF Modal Styles */
.pdf-modal {
  position: fixed;
  z-index: 1000;
  left: 0;
  top: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0,0,0,0.8);
}

.pdf-modal-content {
  background-color: #fefefe;
  margin: 2% auto;
  padding: 0;
  border: none;
  width: 90%;
  height: 90%;
  border-radius: 8px;
  display: flex;
  flex-direction: column;
}

.pdf-modal-header {
  padding: 15px 20px;
  border-bottom: 1px solid #ddd;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.pdf-modal-body {
  flex: 1;
  overflow: auto;
  padding: 20px;
  text-align: center;
}

.pdf-modal-controls {
  padding: 15px 20px;
  border-top: 1px solid #ddd;
  text-align: center;
}

#pdf-canvas {
  max-width: 100%;
  box-shadow: 0 4px 8px rgba(0,0,0,0.1);
}
```

This template structure is ready for PDF.js integration!
