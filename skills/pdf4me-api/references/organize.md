# PDF4me Organize API Reference

The Organize category provides endpoints for managing pages within a PDF — deleting blank or specific pages, extracting pages into a new document, and rotating individual pages or an entire document.

> All requests use `Authorization: Basic <api_key>` and `Content-Type: application/json`.  
> Add `"async": true` to any payload to use asynchronous mode (202 + `Location` polling).

Full docs index: <https://docs.pdf4me.com/pdf4me-api/organize/>

---

## Table of Contents

1. [DeleteBlankPages](#deleteblankpages)
2. [DeletePages](#deletepages)
3. [ExtractPages](#extractpages)
4. [RotatePage](#rotatepage)
5. [RotateDocument](#rotatedocument)

---

## Quick Intent Index

| What the user wants to do                           | Action                                  |
| --------------------------------------------------- | --------------------------------------- |
| Remove blank / empty pages from a PDF automatically | [`DeleteBlankPages`](#deleteblankpages) |
| Delete specific pages by number or range            | [`DeletePages`](#deletepages)           |
| Extract / pull out specific pages into a new PDF    | [`ExtractPages`](#extractpages)         |
| Rotate specific pages within a PDF                  | [`RotatePage`](#rotatepage)             |
| Rotate all pages in an entire PDF document          | [`RotateDocument`](#rotatedocument)     |

---

## DeleteBlankPages

Automatically detect and remove blank pages from a PDF based on a selected deletion criterion.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/DeleteBlankPages`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/organize/delete-blank-pages-from-pdf.md>

### Required Parameters

| JSON Key           | Type   | Required | Allowed Values / Notes                                                                                                                                                                                        |
| ------------------ | ------ | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `docContent`       | Base64 | ✅       | Base64-encoded source PDF content                                                                                                                                                                             |
| `docName`          | String | ✅       | Source file name, e.g. `"document.pdf"`                                                                                                                                                                       |
| `deletePageOption` | String | ✅       | `NoTextNoImages` — remove pages with no text and no images (most thorough) · `NoText` — remove pages with no text (keeps image-only pages) · `NoImages` — remove pages with no images (keeps text-only pages) |

### Example Payload

```json
{
  "docContent": "Please put PDF base64 content",
  "docName": "output.pdf",
  "deletePageOption": "NoTextNoImages"
}
```

### Response

```json
{
  "File Content": "<base64 cleaned PDF>"
}
```

---

## DeletePages

Delete specific pages from a PDF by page number, range, or a combination of both.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/DeletePages`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/organize/delete-pages.md>

### Required Parameters

| JSON Key      | Type   | Required | Allowed Values / Notes                                                                                                    |
| ------------- | ------ | -------- | ------------------------------------------------------------------------------------------------------------------------- |
| `docName`     | String | ✅       | Source file name, e.g. `"document.pdf"`                                                                                   |
| `docContent`  | Base64 | ✅       | Base64-encoded source PDF content                                                                                         |
| `pageNumbers` | String | ✅       | Pages to delete. Supports: individual pages `"1,3,5"`, ranges `"1-5,10-15"`, mixed `"1,3-7,10"`. Page indices start at 1. |

### Example Payload

```json
{
  "docName": "document.pdf",
  "docContent": "Please put PDF base64 content",
  "pageNumbers": "1,3,5"
}
```

### Response

```json
{
  "File Content": "<base64 processed PDF>",
  "File Name": "document.pdf"
}
```

---

## ExtractPages

Extract specific pages from a PDF into a new document, by page number, range, or a combination.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/ExtractPages`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/organize/extract-pages.md>

### Required Parameters

| JSON Key      | Type   | Required | Allowed Values / Notes                                                                                                                     |
| ------------- | ------ | -------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| `docContent`  | Base64 | ✅       | Base64-encoded source PDF content                                                                                                          |
| `docName`     | String | ✅       | Source file name, e.g. `"document.pdf"`                                                                                                    |
| `pageNumbers` | String | ✅       | Pages to extract. Supports: individual pages `"1,3,5"`, ranges `"1-5,10-15"`, mixed `"1,3-7,10"`. Page indices start at 1. Default: `"1"`. |

### Example Payload

```json
{
  "docContent": "Please put PDF base64 content",
  "docName": "document.pdf",
  "pageNumbers": "1,3,5"
}
```

### Response

```json
{
  "File Content": "<base64 extracted PDF>",
  "File Name": "document.pdf"
}
```

---

## RotatePage

Rotate one or more specific pages within a PDF by a given angle. The rest of the document is unchanged.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/RotatePage`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/organize/rotate-page.md>

### Required Parameters

| JSON Key       | Type   | Required | Allowed Values / Notes                                                                                                                    |
| -------------- | ------ | -------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `docContent`   | Base64 | ✅       | Base64-encoded source PDF content                                                                                                         |
| `docName`      | String | ✅       | Source file name, e.g. `"document.pdf"`                                                                                                   |
| `rotationType` | String | ✅       | `90` — 90° clockwise · `180` — 180° · `270` — 270° clockwise · `-90` — 90° counter-clockwise                                              |
| `pages`        | String | ✅       | Pages to rotate. Supports: individual pages `"1,3,5"`, ranges `"1-5,10-15"`, mixed `"1,3-7,10"`. Page indices start at 1. Default: `"1"`. |

### Example Payload

```json
{
  "docContent": "Please put PDF base64 content",
  "docName": "document.pdf",
  "rotationType": "90",
  "pages": "1,3,5"
}
```

### Response

```json
{
  "File Content": "<base64 rotated PDF>",
  "File Name": "document.pdf"
}
```

---

## RotateDocument

Rotate all pages in an entire PDF document by a given angle.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/RotateDocument`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/organize/rotate-document.md>

### Required Parameters

| JSON Key       | Type   | Required | Allowed Values / Notes                                                                       |
| -------------- | ------ | -------- | -------------------------------------------------------------------------------------------- |
| `docContent`   | Base64 | ✅       | Base64-encoded source PDF content                                                            |
| `docName`      | String | ✅       | Source file name, e.g. `"document.pdf"`                                                      |
| `rotationType` | String | ✅       | `90` — 90° clockwise · `180` — 180° · `270` — 270° clockwise · `-90` — 90° counter-clockwise |

### Example Payload

```json
{
  "docContent": "Please put PDF base64 content",
  "docName": "document.pdf",
  "rotationType": "90"
}
```

### Response

```json
{
  "File Content": "<base64 rotated PDF>",
  "File Name": "document.pdf"
}
```
