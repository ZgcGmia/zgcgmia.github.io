/**
 * PDF Viewer Configuration for ZGC AGI Website
 * This file will be used for PDF.js integration
 */

// PDF.js Configuration
const PDFViewerConfig = {
  // PDF.js library settings
  pdfjs: {
    workerSrc: 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js',
    cMapUrl: 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/cmaps/',
    cMapPacked: true
  },
  
  // Viewer settings
  viewer: {
    defaultScale: 'page-width',
    enablePrint: true,
    enableDownload: true,
    enableSearch: true,
    enableNavigation: true,
    showToolbar: true,
    showSidebar: false
  },
  
  // Modal settings
  modal: {
    showCloseButton: true,
    closeOnBackdropClick: true,
    enableFullscreen: true,
    enableZoom: true
  },
  
  // Performance settings
  performance: {
    maxCanvasPixels: 16777216, // 4096x4096
    enableWebGL: true,
    renderingQueue: true
  }
};

// PDF file paths mapping (will be populated dynamically)
const PDFPaths = {
  'naturelm-2025': '/static/publications/naturelm-2025.pdf',
  'sparse-autoencoders-2025': '/static/publications/sparse-autoencoders-2025.pdf',
  'protein-equilibrium-2025': '/static/publications/protein-equilibrium-2025.pdf',
  'redchronos-2025': '/static/publications/redchronos-2025.pdf',
  'no-free-lunch-2025': '/static/publications/no-free-lunch-2025.pdf',
  'textual-embeddings-misuse-2025': '/static/publications/textual-embeddings-misuse-2025.pdf'
  // Add more mappings as PDFs are added
};

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
  module.exports = { PDFViewerConfig, PDFPaths };
}
