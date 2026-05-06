# PDF4me PDF API Reference

The PDF category provides utility endpoints for inspecting and recovering PDF documents — extracting raw document information or structured metadata, and repairing corrupted files.

> All requests use `Authorization: Basic <api_key>` and `Content-Type: application/json`.  
> Add `"async": true` to any payload to use asynchronous mode (202 + `Location` polling).

Full docs index: <https://docs.pdf4me.com/pdf4me-api/pdf/>

---

## Table of Contents

1. [GetPdfInformation](#getpdfinformation)
2. [GetPdfMetadata](#getpdfmetadata)
3. [RepairPdf](#repairpdf)

---

## Quick Intent Index

| What the user wants to do                                                   | Action                                    |
| --------------------------------------------------------------------------- | ----------------------------------------- |
| Get raw document information / properties from a PDF                        | [`GetPdfInformation`](#getpdfinformation) |
| Get structured metadata from a PDF (title, author, page count, encryption…) | [`GetPdfMetadata`](#getpdfmetadata)       |
| Repair a corrupted or damaged PDF                                           | [`RepairPdf`](#repairpdf)                 |

---

## GetPdfInformation

Extract raw document information and metadata properties from a PDF. Returns a single string field (`Metadata Info`) containing the document details.

> **Note:** This endpoint uses title-case JSON keys (`"File Name"`, `"File Content"`) unlike most other PDF4me endpoints.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/GetPdfInformation`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/pdf/get-pdf-information.md>

### Required Parameters

| JSON Key       | Type   | Required | Notes                                                         |
| -------------- | ------ | -------- | ------------------------------------------------------------- |
| `File Name`    | String | ✅       | Source file name with `.pdf` extension, e.g. `"document.pdf"` |
| `File Content` | Base64 | ✅       | Base64-encoded source PDF content                             |

### Example Payload

```json
{
  "File Name": "document.pdf",
  "File Content": "Please put PDF base64 content"
}
```

### Response

```json
{
  "Metadata Info": "Metadata from the input PDF file"
}
```

**Response fields:**

| Field           | Type   | Description                                                                                                                    |
| --------------- | ------ | ------------------------------------------------------------------------------------------------------------------------------ |
| `Metadata Info` | String | Raw document properties including author, title, subject, creation date, modification date, security settings, and permissions |

---

## GetPdfMetadata

Extract structured metadata and document properties from a PDF. Returns multiple typed fields for title, author, page count, encryption status, and more.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/GetPdfMetadata`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/pdf/get-pdf-metadata.md>

### Required Parameters

| JSON Key     | Type   | Required | Notes                                                         |
| ------------ | ------ | -------- | ------------------------------------------------------------- |
| `docContent` | Base64 | ✅       | Base64-encoded source PDF content                             |
| `docName`    | String | ✅       | Source file name with `.pdf` extension, e.g. `"document.pdf"` |

### Example Payload

```json
{
  "docContent": "Please put PDF base64 content",
  "docName": "output.pdf"
}
```

### Response Fields

| Field            | Type    | Description                                         |
| ---------------- | ------- | --------------------------------------------------- |
| `Title`          | String  | Document title                                      |
| `Subject`        | String  | Document subject / description                      |
| `Author`         | String  | Document author                                     |
| `Creator`        | String  | Application used to create the document             |
| `Producer`       | String  | Software used to produce the PDF                    |
| `Page Count`     | Number  | Total number of pages                               |
| `File Size`      | Number  | File size in bytes                                  |
| `PDF Version`    | String  | PDF specification version, e.g. `"1.7"`             |
| `Creation Date`  | String  | Document creation timestamp                         |
| `Modified Date`  | String  | Last modification timestamp                         |
| `Is Encrypted`   | Boolean | Whether the document is encrypted                   |
| `Is Linearized`  | Boolean | Whether the document is optimised for fast web view |
| `PDF Compliance` | String  | PDF/A or other compliance level                     |
| `Is Signed`      | Boolean | Whether the document has a digital signature        |

---

## RepairPdf

Repair a corrupted or damaged PDF document and restore its integrity. Supports partial or full recovery depending on the extent of the damage.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/RepairPdf`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/pdf/repair-pdf-document.md>

### Required Parameters

| JSON Key     | Type   | Required | Notes                                                         |
| ------------ | ------ | -------- | ------------------------------------------------------------- |
| `docContent` | Base64 | ✅       | Base64-encoded content of the corrupted PDF                   |
| `docName`    | String | ✅       | Source file name with `.pdf` extension, e.g. `"document.pdf"` |

### Example Payload

```json
{
  "docContent": "Please put PDF base64 content",
  "docName": "output.pdf"
}
```

### Response

```json
{
  "File Content": "<base64 repaired PDF>"
}
```
