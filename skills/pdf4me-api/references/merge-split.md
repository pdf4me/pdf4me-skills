# PDF4me Merge & Split API Reference

The Merge & Split category provides endpoints for combining multiple PDFs into one, layering PDFs on top of each other, and splitting a single PDF into multiple files — by page number, barcode, Swiss QR code, or text pattern.

> All requests use `Authorization: Basic <api_key>` and `Content-Type: application/json`.  
> Most endpoints accept `async: true` for 202 + `Location` polling. Add `"async": true` to any payload to use asynchronous mode.

Full docs index: <https://docs.pdf4me.com/pdf4me-api/merge-split/>

---

## Table of Contents

1. [Merge](#merge)
2. [MergeOverlay](#mergeoverlay)
3. [SplitPDF](#splitpdf)
4. [SplitPdfByBarcode](#splitpdfbybarcode)
5. [SplitPdfBySwissQR](#splitpdfbyswissqr)
6. [SplitByText](#splitbytext)

---

## Quick Intent Index

| What the user wants to do                                | Action                                    |
| -------------------------------------------------------- | ----------------------------------------- |
| Merge / combine multiple PDFs into one                   | [`Merge`](#merge)                         |
| Overlay / layer one PDF on top of another                | [`MergeOverlay`](#mergeoverlay)           |
| Split a PDF by page number, range, or recurring interval | [`SplitPDF`](#splitpdf)                   |
| Split a PDF at pages that contain a barcode value        | [`SplitPdfByBarcode`](#splitpdfbybarcode) |
| Split a PDF at pages that contain a Swiss QR bill code   | [`SplitPdfBySwissQR`](#splitpdfbyswissqr) |
| Split a PDF at pages that contain specific text          | [`SplitByText`](#splitbytext)             |

---

## Merge

Merge multiple PDF files into a single consolidated PDF document.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/Merge`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/merge-split/merge.md>

### Required Parameters

| JSON Key     | Type            | Required | Notes                                                                                   |
| ------------ | --------------- | -------- | --------------------------------------------------------------------------------------- |
| `docContent` | Array of Base64 | ✅       | Array of base64-encoded PDF file contents — one entry per file to merge, in merge order |
| `docName`    | String          | ✅       | Output file name, e.g. `"output.pdf"`                                                   |

### Example Payload

```json
{
  "docContent": [
    "Please put First PDF base64 content",
    "Please put Second PDF base64 content"
  ],
  "docName": "output.pdf"
}
```

### Response

```json
{
  "File Content": "<base64 merged PDF>",
  "File Name": "output.pdf"
}
```

---

## MergeOverlay

Merge two PDF files by layering one directly on top of the other (overlay/stamp). The base document is the bottom layer; the layer document is placed on top.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/MergeOverlay`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/merge-split/merge-overlay.md>

### Required Parameters

| JSON Key          | Type   | Required | Notes                                             |
| ----------------- | ------ | -------- | ------------------------------------------------- |
| `baseDocContent`  | Base64 | ✅       | Base64-encoded content of the base (bottom) PDF   |
| `baseDocName`     | String | ✅       | Filename of the base PDF, e.g. `"base.pdf"`       |
| `layerDocContent` | Base64 | ✅       | Base64-encoded content of the overlay (top) PDF   |
| `layerDocName`    | String | ✅       | Filename of the overlay PDF, e.g. `"overlay.pdf"` |

### Example Payload

```json
{
  "baseDocContent": "Please put First PDF base64 content",
  "baseDocName": "output.pdf",
  "layerDocContent": "Please put Second PDF base64 content",
  "layerDocName": "output.pdf"
}
```

### Response

```json
{
  "File Content": "<base64 merged PDF>",
  "File Name": "output.pdf"
}
```

---

## SplitPDF

Split a PDF into multiple files based on page numbers, recurring page intervals, page ranges, or a custom page sequence.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/SplitPDF`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/merge-split/split-pdf.md>

### Required Parameters

| JSON Key      | Type   | Required | Allowed Values / Notes                                                                           |
| ------------- | ------ | -------- | ------------------------------------------------------------------------------------------------ |
| `docContent`  | Base64 | ✅       | Base64-encoded source PDF content                                                                |
| `docName`     | String | ✅       | Source file name, e.g. `"document.pdf"`                                                          |
| `splitAction` | String | ✅       | `RecurringSplitAfterPage` · `SplitAfterPage` · `SplitSequence` · `SplitRanges` — see notes below |
| `fileNaming`  | String | ✅       | Naming convention for output files, e.g. `"NameAsPerOrder"`                                      |

### splitAction Behaviour

| Value                     | Behaviour                                                                                   |
| ------------------------- | ------------------------------------------------------------------------------------------- |
| `RecurringSplitAfterPage` | Split every N pages. Set `splitActionNumber` to N. A 21-page PDF with N=4 → 6 output files. |
| `SplitAfterPage`          | Split once after page N. Set `splitActionNumber` to N. Always produces 2 output files.      |
| `SplitSequence`           | Split at specific page numbers. Set `splitSequence` to an array, e.g. `[1, 3, 8]`.          |
| `SplitRanges`             | Extract one or more page ranges. Set `splitRanges` to a string, e.g. `"1-4"` or `"10-21"`.  |

### Optional / Conditional Parameters

| JSON Key            | Type            | Default | Notes                                                                                  |
| ------------------- | --------------- | ------- | -------------------------------------------------------------------------------------- |
| `splitActionNumber` | Number          | —       | Page interval or page number; used with `RecurringSplitAfterPage` and `SplitAfterPage` |
| `splitSequence`     | Array of Number | —       | Page split points; used with `SplitSequence`                                           |
| `splitRanges`       | String          | —       | Page range string, e.g. `"1-4"`; used with `SplitRanges`                               |

### Example Payload

```json
{
  "docContent": "Please put PDF base64 content",
  "docName": "output.pdf",
  "splitAction": "RecurringSplitAfterPage",
  "splitActionNumber": 1,
  "fileNaming": "NameAsPerOrder"
}
```

### Response

```json
{
  "splited Documents": [ ... ],
  "File Name": "output.pdf",
  "File Content": "<base64>"
}
```

---

## SplitPdfByBarcode

Split a PDF into multiple files at pages where a specified barcode value is found.

> **Note:** The endpoint path contains `_old` as a suffix — this is correct and required.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/SplitPdfByBarcode_old`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/merge-split/split-by-barcode.md>

### Required Parameters

| JSON Key                                       | Type    | Required | Allowed Values / Notes                                                                                               |
| ---------------------------------------------- | ------- | -------- | -------------------------------------------------------------------------------------------------------------------- |
| `DocContent`                                   | Base64  | ✅       | Base64-encoded source PDF content                                                                                    |
| `DocName`                                      | String  | ✅       | Source file name, e.g. `"document.pdf"`                                                                              |
| `Barcode String`                               | String  | ✅       | The barcode text/pattern to search for, e.g. `"barcode_text"`                                                        |
| `Barcode Filter`                               | Enum    | ✅       | `Contains` · `Equals` · `StartsWith` · `EndsWith`                                                                    |
| `Barcode Type`                                 | String  | ✅       | Barcode format, e.g. `"Code128"`, `"QRCode"`, `"EAN13"`                                                              |
| `Split Barcode Page`                           | String  | ✅       | `Before` — split before the barcode page · `After` — split after the barcode page                                    |
| `Combine Pages With Same Consecutive Barcodes` | Boolean | ✅       | `true` to group consecutive pages with identical barcodes into one output file; `false` to split at every occurrence |
| `Pdf Render Dpi`                               | String  | ✅       | DPI for rendering during barcode recognition, e.g. `"300"` — higher = better accuracy, slower processing             |

### Example Payload

```json
{
  "DocName": "document.pdf",
  "DocContent": "Please put PDF base64 content",
  "Barcode String": "barcode_text",
  "Barcode Filter": "Contains",
  "Barcode Type": "Code128",
  "Split Barcode Page": "After",
  "Combine Pages With Same Consecutive Barcodes": true,
  "Pdf Render Dpi": "300"
}
```

### Response

```json
{
  "File Content": "<base64 split PDF>",
  "File Name": "document.pdf"
}
```

---

## SplitPdfBySwissQR

Split a PDF into multiple files at pages that contain a Swiss QR bill (payment slip). Commonly used to separate Swiss QR-coded invoices.

> **Note:** Despite the different purpose, this endpoint shares the same path as the generic barcode splitter — `/api/v2/SplitPdfByBarcode` (without the `_old` suffix).

**Endpoint:** `POST https://api.pdf4me.com/api/v2/SplitPdfByBarcode`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/merge-split/split-pdf-by-swiss-qr.md>

### Required Parameters

| JSON Key                           | Type    | Required | Allowed Values / Notes                                                                                                                 |
| ---------------------------------- | ------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| `File Content`                     | Base64  | ✅       | Base64-encoded source PDF content                                                                                                      |
| `File Name`                        | String  | ✅       | Source file name, e.g. `"document.pdf"`                                                                                                |
| `Split QR Page`                    | Enum    | ✅       | `After` — split after the QR page · `Before` — split before the QR page (the QR page becomes the first page of the resulting document) |
| `PDF Render DPI`                   | Enum    | ✅       | `100` · `150` · `200` · `250` — rendering resolution for QR recognition; higher = better accuracy                                      |
| `Combine Pages With Same Barcodes` | Boolean | ✅       | `true` to merge consecutive pages with identical QR codes into one document                                                            |
| `Return as Zip`                    | Boolean | ✅       | `true` to receive all split files packaged in a ZIP archive                                                                            |

### Example Payload

```json
{
  "File Content": "Please put PDF base64 content",
  "File Name": "document.pdf",
  "Split QR Page": "After",
  "PDF Render DPI": "200",
  "Combine Pages With Same Barcodes": false,
  "Return as Zip": false
}
```

### Response

```json
{
  "File Content": "<base64 split PDF or ZIP>",
  "File Name": "document.pdf"
}
```

---

## SplitByText

Split a PDF into multiple files at pages that contain a specific text string or pattern.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/SplitByText`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/merge-split/split-pdf-by-text.md>

### Required Parameters

| JSON Key        | Type   | Required | Allowed Values / Notes                                                              |
| --------------- | ------ | -------- | ----------------------------------------------------------------------------------- |
| `docContent`    | Base64 | ✅       | Base64-encoded source PDF content                                                   |
| `docName`       | String | ✅       | Source file name, e.g. `"document.pdf"`                                             |
| `text`          | String | ✅       | The text string or pattern to search for on each page, e.g. `"Chapter 1"`           |
| `splitTextPage` | String | ✅       | `before` — split before the matching page · `after` — split after the matching page |
| `fileNaming`    | String | ✅       | Naming convention for output files, e.g. `"NameAsPerOrder"`                         |

### Example Payload

```json
{
  "docContent": "Please put PDF base64 content",
  "docName": "output.pdf",
  "text": "Chapter 1",
  "splitTextPage": "before",
  "fileNaming": "NameAsPerOrder"
}
```

### Response

```json
{
  "File Content": "<base64 split PDF>",
  "File Name": "output.pdf"
}
```
