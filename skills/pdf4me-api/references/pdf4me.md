# PDF4me Platform API Reference

The PDF4me platform category provides endpoints for webhook-based workflow integration (e.g. Power Automate) and in-document annotation management.

> **Base URL:** `POST https://api.pdf4me.com/api/v2/<ActionName>`  
> Auth: `Authorization: Basic <api_key>`, `Content-Type: application/json`.

> **Response shape** for both endpoints:  
> `{ "File Content": "<base64>" }`

Full docs index: <https://docs.pdf4me.com/pdf4me-api/pdf4me/>

---

## Table of Contents

1. [WebhookSubscribe (Get Document from PDF4me)](#webhooksubscribe)
2. [UpdateHyperlinkAnnotation](#updatehyperlinkannotation)

---

## Quick Intent Index

| What the user wants to do                                               | Action                                                    |
| ----------------------------------------------------------------------- | --------------------------------------------------------- |
| Trigger a Power Automate flow / webhook when a PDF4me document is ready | [`WebhookSubscribe`](#webhooksubscribe)                   |
| Update / replace hyperlink URLs or text in a PDF                        | [`UpdateHyperlinkAnnotation`](#updatehyperlinkannotation) |

---

## WebhookSubscribe

Register a webhook callback URL so that PDF4me triggers a Power Automate (or any HTTP) flow when a document becomes available.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/WebhookSubscribe`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/pdf4me/get-document-from-pdf4me.md>

### Required Parameters

| JSON Key      | Type   | Required | Notes                                                                                                                            |
| ------------- | ------ | -------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `docName`     | String | ✅       | Document filename, e.g. `"output_text"` or `"document.pdf"`                                                                      |
| `CallBackUrl` | String | ✅       | Publicly accessible URL that PDF4me will POST to when the document is ready, e.g. `"https://prod-xx.westus.logic.azure.com/..."` |

### Example Payload

```json
{
  "docName": "output.pdf",
  "CallBackUrl": "https://prod-xx.westus.logic.azure.com/workflows/..."
}
```

### Response

```json
{
  "File Content": "<base64 document content>"
}
```

---

## UpdateHyperlinkAnnotation

Find hyperlink annotations in a PDF by text or URL and replace their display text and/or destination URL. Multiple updates can be batched in a single request.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/UpdateHyperlinkAnnotation`  
**Docs:** <https://docs.pdf4me.com/pdf4me-api/pdf4me/update-hyperlinks-annotation.md>

### Required Parameters

| JSON Key                        | Type   | Required | Notes                                                     |
| ------------------------------- | ------ | -------- | --------------------------------------------------------- |
| `docName`                       | String | ✅       | PDF filename with `.pdf` extension, e.g. `"document.pdf"` |
| `docContent`                    | Base64 | ✅       | Base64-encoded PDF content                                |
| `updatehyperlinkannotationlist` | Array  | ✅       | One or more update objects (see fields below)             |

**Each item in `updatehyperlinkannotationlist`:**

| Field              | Type    | Required | Notes                                                                   |
| ------------------ | ------- | -------- | ----------------------------------------------------------------------- |
| `SearchOn`         | String  | ✅       | How to locate the hyperlink, e.g. `"Text"`                              |
| `SearchValue`      | String  | ✅       | Value to search for, e.g. `"Example 1"`                                 |
| `IsExpression`     | Boolean | ✅       | `true` = use regex matching, `false` = exact match                      |
| `TextCurrentValue` | String  | ✅       | Current display text of the hyperlink to update                         |
| `TextNewValue`     | String  | ✅       | New display text to apply                                               |
| `URLCurrentValue`  | String  | ✅       | Current URL of the hyperlink to update, e.g. `"http://www.google.com/"` |
| `URLNewValue`      | String  | ✅       | New URL to apply, e.g. `"www.pdf4me.com"`                               |

### Example Payload

```json
{
  "docName": "document.pdf",
  "docContent": "<base64>",
  "updatehyperlinkannotationlist": [
    {
      "SearchOn": "Text",
      "SearchValue": "Example 1",
      "IsExpression": true,
      "TextCurrentValue": "Example 1",
      "TextNewValue": "Example 2",
      "URLCurrentValue": "http://www.google.com/",
      "URLNewValue": "www.pdf4me.com"
    },
    {
      "SearchOn": "Text",
      "SearchValue": "Example 2",
      "IsExpression": true,
      "TextCurrentValue": "Example 2",
      "TextNewValue": "Example 1",
      "URLCurrentValue": "www.pdf4me.com",
      "URLNewValue": "www.google.com"
    }
  ]
}
```

### Response

```json
{
  "File Content": "<base64 PDF with updated hyperlinks>"
}
```
