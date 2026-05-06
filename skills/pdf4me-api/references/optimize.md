# PDF4me Optimize API Reference

The Optimize category provides endpoints for reducing PDF file sizes using a range of compression profiles — from maximum compression for storage savings to print-ready or web-optimized output.

> All requests use `Authorization: Basic <api_key>` and `Content-Type: application/json`.  
> Add `"async": true` to any payload to use asynchronous mode (202 + `Location` polling).

Full docs index: <https://docs.pdf4me.com/pdf4me-api/optimize/>

---

## Table of Contents

1. [Optimize (Compress PDF)](#optimize-compress-pdf)

---

## Quick Intent Index

| What the user wants to do                | Action                                                                                |
| ---------------------------------------- | ------------------------------------------------------------------------------------- |
| Compress / reduce the file size of a PDF | [`Optimize`](#optimize-compress-pdf)                                                  |
| Optimize a PDF for web delivery          | [`Optimize`](#optimize-compress-pdf) with `optimizeProfile: "Web"`                    |
| Optimize a PDF for printing              | [`Optimize`](#optimize-compress-pdf) with `optimizeProfile: "Print"`                  |
| Maximum compression of a PDF             | [`Optimize`](#optimize-compress-pdf) with `optimizeProfile: "Max"` or `"CompressMax"` |

---

## Optimize (Compress PDF)

Compress a PDF document to reduce its file size using a selectable compression profile. Achieves 20–80% file size reduction while maintaining document quality.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/Optimize`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/optimize/compress-pdf.md>

### Required Parameters

| JSON Key          | Type   | Required | Allowed Values / Notes                                                                                                  |
| ----------------- | ------ | -------- | ----------------------------------------------------------------------------------------------------------------------- |
| `docContent`      | Base64 | ✅       | Base64-encoded source PDF content. Max 100 MB (recommend under 50 MB). Do not include a data URL prefix or line breaks. |
| `docName`         | String | ✅       | Source file name with `.pdf` extension, e.g. `"document.pdf"`                                                           |
| `optimizeProfile` | Enum   | ✅       | See profile table below                                                                                                 |

### Optimize Profile Values

| Value         | Description                                                                  |
| ------------- | ---------------------------------------------------------------------------- |
| `Default`     | Balanced compression for general use                                         |
| `Web`         | Small file size, fast download, optimised for online viewing                 |
| `WebMax`      | Maximum web optimisation                                                     |
| `Print`       | Correct fonts and colours, suitable for printing (minor image DPI reduction) |
| `PrintMax`    | Maximum print optimisation                                                   |
| `PrintGray`   | Grayscale print optimisation                                                 |
| `Max`         | Maximum file size reduction                                                  |
| `Compress`    | Standard compression                                                         |
| `CompressMax` | Maximum compression                                                          |

### Example Payload

```json
{
  "docContent": "Please put PDF base64 content",
  "docName": "output.pdf",
  "optimizeProfile": "Web"
}
```

### Response

```json
{
  "File Content": "<base64 compressed PDF>",
  "File Name": "output.pdf"
}
```
