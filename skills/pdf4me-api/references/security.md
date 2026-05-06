# PDF4me Security API Reference

The Security category provides endpoints for adding password protection to PDF documents and removing it — covering the full lifecycle of PDF access control.

> All requests use `Authorization: Basic <api_key>` and `Content-Type: application/json`.  
> Add `"async": true` to any payload to use asynchronous mode (202 + `Location` polling).

Full docs index: <https://docs.pdf4me.com/pdf4me-api/security/>

---

## Table of Contents

1. [Protect](#protect)
2. [Unlock](#unlock)

---

## Quick Intent Index

| What the user wants to do                              | Action                |
| ------------------------------------------------------ | --------------------- |
| Password-protect / encrypt a PDF                       | [`Protect`](#protect) |
| Set permissions (print, copy, annotate, etc.) on a PDF | [`Protect`](#protect) |
| Remove password protection from a PDF                  | [`Unlock`](#unlock)   |
| Unlock a password-protected PDF                        | [`Unlock`](#unlock)   |

---

## Protect

Apply password encryption and permission restrictions to a PDF document.

> **Note:** The payload uses camelCase keys (`docContent`, `docName`, `password`, `pdfPermission`) despite the docs referring to some fields with title-case labels.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/Protect`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/security/protect-document.md>

### Required Parameters

| JSON Key        | Type   | Required | Allowed values / Notes                                       |
| --------------- | ------ | -------- | ------------------------------------------------------------ |
| `docContent`    | Base64 | ✅       | Base64-encoded source PDF content                            |
| `docName`       | String | ✅       | Source filename with `.pdf` extension, e.g. `"document.pdf"` |
| `password`      | String | ✅       | Password to apply to the protected PDF, e.g. `"1234"`        |
| `pdfPermission` | Enum   | ✅       | See permission values below                                  |

**`pdfPermission` allowed values:**

| Value                  | Description               |
| ---------------------- | ------------------------- |
| `All`                  | Grant all permissions     |
| `None`                 | Deny all permissions      |
| `Copy`                 | Allow copying content     |
| `Annotate`             | Allow annotations         |
| `Fill Forms`           | Allow form filling        |
| `Support Disabilities` | Allow accessibility tools |
| `Assemble`             | Allow document assembly   |
| `Digital Print`        | Allow digital printing    |

### Example Payload

```json
{
  "docContent": "Please put PDF base64 content",
  "docName": "output.pdf",
  "password": "1234",
  "pdfPermission": "All"
}
```

### Response

```json
{
  "File Content": "<base64 protected PDF>",
  "File Name": "Output file name from PDF4me protect action"
}
```

---

## Unlock

Remove password protection from a PDF document to restore full access.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/Unlock`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/security/unlock-pdf.md>

### Required Parameters

| JSON Key     | Type   | Required | Notes                                                        |
| ------------ | ------ | -------- | ------------------------------------------------------------ |
| `docContent` | Base64 | ✅       | Base64-encoded content of the password-protected PDF         |
| `docName`    | String | ✅       | Source filename with `.pdf` extension, e.g. `"document.pdf"` |
| `password`   | String | ✅       | Current password of the protected PDF, e.g. `"1234"`         |

### Example Payload

```json
{
  "docContent": "Please put PDF base64 content",
  "docName": "output.pdf",
  "password": "1234"
}
```

### Response

```json
{
  "File Content": "<base64 unlocked PDF>"
}
```

> **Note:** Response contains only `File Content` — no `File Name` field is returned.
