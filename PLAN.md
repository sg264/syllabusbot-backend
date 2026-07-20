# Plan: Add OCR Support to Course AI Assistant

## Objective
Add OCR support for scanned PDFs and handwritten notes to the existing Course AI Assistant without modifying:
- API endpoints (/upload, /chat, /status, /health)
- Frontend code
- Embedding pipeline or retrieval logic
- Database schema
- ChromaDB upsert behavior

## Changes Required
Modify only the document extraction layer in `build.py`:
1. Enhance the `read_pdf` function to:
   - First attempt standard text extraction with PdfReader
   - If extracted text is insufficient (< MIN_TEXT_LENGTH chars), fall back to OCR
   - Use PyMuPDF (fitz) to render PDF pages to images (300 DPI)
   - Optionally preprocess images with OpenCV (grayscale, denoising, adaptive thresholding, contrast enhancement, sharpening)
   - Use EasyOCR to extract text from processed images
   - Log whether standard extraction or OCR was used for each PDF
2. Preserve all existing functionality for non-PDF files (.docx, .pptx, .txt)
3. Maintain identical chunking, embedding generation, metadata handling, and upsert behavior
4. Add robust error handling so OCR failures on one file don't stop the entire indexing process

## Implementation Details
- Extract text using PdfReader.extract_text() first
- Define MIN_TEXT_LENGTH threshold (e.g., 50 characters) to trigger OCR fallback
- For OCR path:
  - Use fitz.open() to load PDF
  - For each page: get_pixmap(dpi=300) → numpy array → grayscale
  - Optional preprocessing (if opencv-python available):
    * cv2.fastNlMeansDenoising
    * cv2.adaptiveThreshold (GAUSSIAN_C)
    * cv2.createCLAHE (contrast enhancement)
    * Sharpening kernel filter
  - Use easyocr.Reader(['en'], gpu=False).readtext() on processed image
  - Concatenate text from all pages
- Log processing method and character count for each file
- Wrap OCR in try-catch to continue processing other files on failure
- Preserve existing chunking (CHUNK_SIZE=1000, OVERLAP=200)
- Preserve existing embedding call (get_embedding with input_type="passage")
- Preserve existing metadata (subject, filename, path)
- Preserve existing ID generation and upsert logic

## Dependencies to Ensure
- easyocr (already in requirements)
- pymupdf (fitz) (already in requirements)
- opencv-python (optional - graceful fallback if not installed)

## Testing Approach
1. Verify existing text-based PDFs still work (no OCR triggered)
2. Test with scanned PDFs (OCR should activate)
3. Test with image-only PDFs
4. Verify non-PDF files unchanged
5. Confirm end-to-end flow: upload → build → chat works
6. Check that metadata and chunking remain consistent