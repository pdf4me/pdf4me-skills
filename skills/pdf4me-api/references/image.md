# PDF4me Image API Reference

The Image category provides endpoints for watermarking, compressing, converting, resizing, rotating, cropping, flipping, and analysing images. Every call is a POST to `https://api.pdf4me.com/api/v2/<ActionName>` with `Authorization: Basic <api_key>` and `Content-Type: application/json`. File data is always base64-encoded.

> **Note on unusual field names:** Several endpoints (FlipImage, GetImageMetadata, RotateImage) expose field names in Indonesian (e.g. `Jenis orientasi`, `Nama file`). Use the exact key strings shown in each section below.

Full Image docs index: https://docs.pdf4me.com/pdf4me-api/image/

---

## Table of Contents

1. [AddImageWatermarkToImage](#addimagewatertmarktoimage)
2. [AddTextWatermarkToImage](#addtextwatermarktoimage)
3. [CompressImage](#compressimage)
4. [ConvertImageFormat](#convertimageformat)
5. [CreateImages (PDF to Image)](#createimages)
6. [CropImage](#cropimage)
7. [FlipImage](#flipimage)
8. [GetImageMetadata](#getimagemetadata)
9. [ImageExtractText](#imageextracttext)
10. [ResizeImage](#resizeimage)
11. [RotateImageByExifData](#rotateimagebyexifdata)
12. [RotateImage](#rotateimage)
13. [RemoveEXIFTagsFromImage](#removeexiftagsfromimage)

---

## Quick Index

| User intent                                              | Action                                                 |
| -------------------------------------------------------- | ------------------------------------------------------ |
| Add an image logo/watermark on top of an image           | [AddImageWatermarkToImage](#addimagewatertmarktoimage) |
| Add a text watermark or label to an image                | [AddTextWatermarkToImage](#addtextwatermarktoimage)    |
| Compress / reduce the file size of an image              | [CompressImage](#compressimage)                        |
| Convert an image from one format to another              | [ConvertImageFormat](#convertimageformat)              |
| Convert a PDF page to an image / generate thumbnail      | [CreateImages](#createimages)                          |
| Crop an image (remove borders or extract a region)       | [CropImage](#cropimage)                                |
| Flip an image horizontally or vertically / mirror it     | [FlipImage](#flipimage)                                |
| Read properties / metadata from an image                 | [GetImageMetadata](#getimagemetadata)                  |
| Extract / OCR text from an image                         | [ImageExtractText](#imageextracttext)                  |
| Resize an image to specific dimensions or by percentage  | [ResizeImage](#resizeimage)                            |
| Auto-rotate an image using its embedded EXIF orientation | [RotateImageByExifData](#rotateimagebyexifdata)        |
| Rotate an image by a specific angle                      | [RotateImage](#rotateimage)                            |
| Strip / remove EXIF metadata tags from an image          | [RemoveEXIFTagsFromImage](#removeexiftagsfromimage)    |

---

## AddImageWatermarkToImage

Overlay a watermark image on top of a source image.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/AddImageWatermarkToImage`  
**Docs:** https://docs.pdf4me.com/pdf4me-api/image/add-image-watermark-to-image.md

### Required Parameters

| JSON Key               | Type   | Required | Notes                                                                                                               |
| ---------------------- | ------ | -------- | ------------------------------------------------------------------------------------------------------------------- |
| `docName`              | String | Yes      | Source image filename with extension, e.g. `photo.jpg`                                                              |
| `docContent`           | Base64 | Yes      | Base64-encoded source image                                                                                         |
| `WatermarkFileName`    | String | Yes      | Watermark image filename with extension                                                                             |
| `WatermarkFileContent` | Base64 | Yes      | Base64-encoded watermark image                                                                                      |
| `Position`             | String | Yes      | `topright`, `topleft`, `bottomright`, `bottomleft`, `centralhorizontal`, `diagonal`, `centralvertical`, or `custom` |

### Optional Parameters

| JSON Key           | Type    | Default | Notes                                                |
| ------------------ | ------- | ------- | ---------------------------------------------------- |
| `Opacity`          | Float   | `1.0`   | 0.0 (transparent) – 1.0 (opaque)                     |
| `HorizontalOffset` | Integer | `0`     | Pixels to shift watermark horizontally               |
| `VerticalOffset`   | Integer | `0`     | Pixels to shift watermark vertically                 |
| `PositionX`        | Float   | `0`     | Exact X coordinate; used when `Position` is `custom` |
| `PositionY`        | Float   | `0`     | Exact Y coordinate; used when `Position` is `custom` |
| `Rotation`         | Float   | `0`     | Rotation angle in degrees (0–360)                    |

### Response

```json
{ "File Content": "<base64 watermarked image>" }
```

### Example Payload

```json
{
  "docName": "photo.jpg",
  "docContent": "<base64>",
  "WatermarkFileName": "logo.png",
  "WatermarkFileContent": "<base64>",
  "Position": "diagonal",
  "Opacity": 0.5,
  "PositionX": 0,
  "PositionY": 0,
  "Rotation": 0
}
```

---

## AddTextWatermarkToImage

Overlay a text string as a watermark on an image with full font, colour, and positioning control.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/AddTextWatermarkToImage`  
**Docs:** https://docs.pdf4me.com/pdf4me-api/image/add-text-watermark-to-image.md

### Required Parameters

| JSON Key         | Type    | Required | Notes                                                                                                               |
| ---------------- | ------- | -------- | ------------------------------------------------------------------------------------------------------------------- |
| `docName`        | String  | Yes      | Source image filename with extension                                                                                |
| `docContent`     | Base64  | Yes      | Base64-encoded source image                                                                                         |
| `WatermarkText`  | String  | Yes      | Text string to render as watermark                                                                                  |
| `TextPosition`   | String  | Yes      | `topright`, `topleft`, `bottomright`, `bottomleft`, `centralhorizontal`, `diagonal`, `centralvertical`, or `custom` |
| `TextFontFamily` | String  | Yes      | Font family name, e.g. `Arial`, `Times New Roman`                                                                   |
| `IsUnderline`    | Boolean | Yes      | `true` to underline the text                                                                                        |
| `IsItalic`       | Boolean | Yes      | `true` to italicise the text                                                                                        |

### Optional Parameters

| JSON Key        | Type    | Default     | Notes                                                    |
| --------------- | ------- | ----------- | -------------------------------------------------------- |
| `TextFontSize`  | Integer | `30`        | Font size in points                                      |
| `TextColour`    | String  | `"#b4351a"` | Hex colour code or colour name                           |
| `IsBold`        | Boolean | `false`     | `true` to bold the text                                  |
| `Opacity`       | Float   | `1`         | 0.0 (transparent) – 1.0 (opaque)                         |
| `RotationAngle` | Float   | `0`         | Text rotation in degrees                                 |
| `PositionX`     | Float   | `272.0`     | Exact X coordinate; used when `TextPosition` is `custom` |
| `PositionY`     | Float   | `0`         | Exact Y coordinate; used when `TextPosition` is `custom` |

### Response

```json
{ "File Content": "<base64 watermarked image>" }
```

### Example Payload

```json
{
  "docName": "photo.jpg",
  "docContent": "<base64>",
  "WatermarkText": "CONFIDENTIAL",
  "TextPosition": "diagonal",
  "TextFontFamily": "Arial",
  "TextFontSize": 40,
  "TextColour": "#FF0000",
  "IsBold": true,
  "IsUnderline": false,
  "IsItalic": false,
  "Opacity": 0.6,
  "RotationAngle": 0,
  "PositionX": 272.0,
  "PositionY": 0
}
```

---

## CompressImage

Compress an image to reduce its file size with configurable quality levels. Supports JPG, PNG, and WebP.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/CompressImage`  
**Docs:** https://docs.pdf4me.com/pdf4me-api/image/compress-image.md

### Required Parameters

| JSON Key           | Type   | Required | Allowed Values / Notes                                      |
| ------------------ | ------ | -------- | ----------------------------------------------------------- |
| `docName`          | String | Yes      | Source image filename with extension, e.g. `photo.jpg`      |
| `docContent`       | Base64 | Yes      | Base64-encoded image (JPG, PNG, or WebP; max 50 MB)         |
| `imageType`        | String | Yes      | Output format: `JPG`, `PNG`, `WebP`                         |
| `compressionLevel` | String | Yes      | `Max` (80–90% reduction), `Medium` (60–70%), `Low` (30–40%) |

### Response

```json
{
  "File Content": "<base64 compressed image>",
  "File Name": "output filename"
}
```

### Example Payload

```json
{
  "docName": "photo.jpg",
  "docContent": "<base64>",
  "imageType": "JPG",
  "compressionLevel": "Medium"
}
```

---

## ConvertImageFormat

Convert an image from one format to another (BMP, GIF, JPG, PNG, TIFF).

**Endpoint:** `POST https://api.pdf4me.com/api/v2/ConvertImageFormat`  
**Docs:** https://docs.pdf4me.com/pdf4me-api/image/convert-image-format.md

### Required Parameters

| JSON Key             | Type   | Required | Allowed Values / Notes                             |
| -------------------- | ------ | -------- | -------------------------------------------------- |
| `docName`            | String | Yes      | Source image filename with extension               |
| `docContent`         | Base64 | Yes      | Base64-encoded source image                        |
| `CurrentImageFormat` | String | Yes      | Current format: `BMP`, `GIF`, `JPG`, `PNG`, `TIFF` |
| `NewImageFormat`     | String | Yes      | Target format: `BMP`, `GIF`, `JPG`, `PNG`, `TIFF`  |

### Response

```json
{
  "File Content": "<base64 converted image>",
  "File Name": "output filename"
}
```

### Example Payload

```json
{
  "docName": "photo.jpg",
  "docContent": "<base64>",
  "CurrentImageFormat": "JPG",
  "NewImageFormat": "PNG"
}
```

---

## CreateImages

Convert one or more pages of a PDF into images (thumbnail generation).

**Endpoint:** `POST https://api.pdf4me.com/api/v2/CreateImages`  
**Docs:** https://docs.pdf4me.com/pdf4me-api/image/create-image-from-pdf.md

### Required Parameters

| JSON Key                     | Type        | Required | Allowed Values / Notes                                                                                  |
| ---------------------------- | ----------- | -------- | ------------------------------------------------------------------------------------------------------- |
| `docname`                    | String      | Yes      | Source PDF filename, e.g. `document.pdf`                                                                |
| `docContent`                 | Base64      | Yes      | Base64-encoded PDF                                                                                      |
| `imageAction.ImageExtension` | String/Enum | Yes      | Output image format: `JPG`, `JPEG`, `BMP`, `GIF`, `JB2`, `JP2`, `JPF`, `JPX`, `PNG`, `TIF`, `TIFF`      |
| `imageAction.WidthPixel`     | Numeric     | Yes      | Output width in pixels (height follows aspect ratio). Typical: thumbnails `150`–`400`, web `800`–`1200` |

### Optional Parameters

| JSON Key                            | Type   | Default | Notes                                                                                     |
| ----------------------------------- | ------ | ------- | ----------------------------------------------------------------------------------------- |
| `pageNrs`                           | String | `"1"`   | Pages to convert. Examples: `"all"`, `"1,3,5"`, `"2-5"`, `"7-"`, `"last"`. First page = 1 |
| `imageAction.PageSelection.PageNrs` | Array  | —       | Alternative page selection as an integer array, e.g. `[1, 2]`                             |

### Response

```json
{
  "File Content": "<base64 image>",
  "File Name": "output filename"
}
```

### Example Payload

```json
{
  "docname": "document.pdf",
  "docContent": "<base64>",
  "imageAction": {
    "WidthPixel": "800",
    "ImageExtension": "jpeg",
    "PageSelection": {
      "PageNrs": [1]
    }
  },
  "pageNrs": "1"
}
```

---

## CropImage

Crop an image either by removing border pixels or by extracting a rectangular region.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/CropImage?schemaVal=Border`  
**Docs:** https://docs.pdf4me.com/pdf4me-api/image/crop-image.md

### Required Parameters

| JSON Key       | Type    | Required             | Allowed Values / Notes                                          |
| -------------- | ------- | -------------------- | --------------------------------------------------------------- |
| `docName`      | String  | Yes                  | Source image filename                                           |
| `docContent`   | Base64  | Yes                  | Base64-encoded source image                                     |
| `CropType`     | String  | Yes                  | `Border` — remove border pixels; `Rectangle` — extract a region |
| `LeftBorder`   | Integer | Yes (Border mode)    | Pixels to remove from the left edge                             |
| `RightBorder`  | Integer | Yes (Border mode)    | Pixels to remove from the right edge                            |
| `TopBorder`    | Integer | Yes (Border mode)    | Pixels to remove from the top edge                              |
| `BottomBorder` | Integer | Yes (Border mode)    | Pixels to remove from the bottom edge                           |
| `UpperLeftX`   | Integer | Yes (Rectangle mode) | X coordinate of the crop area's upper-left corner               |
| `UpperLeftY`   | Integer | Yes (Rectangle mode) | Y coordinate of the crop area's upper-left corner               |
| `Width`        | Integer | Yes (Rectangle mode) | Width of the crop region in pixels                              |
| `Height`       | Integer | Yes (Rectangle mode) | Height of the crop region in pixels                             |

> Provide all parameters even if some are irrelevant for the chosen `CropType`; set unused fields to `0`.

### Response

```json
{ "File Content": "<base64 cropped image>" }
```

### Example Payload (Border crop)

```json
{
  "docName": "photo.jpg",
  "docContent": "<base64>",
  "CropType": "Border",
  "LeftBorder": 10,
  "RightBorder": 20,
  "TopBorder": 20,
  "BottomBorder": 20,
  "UpperLeftX": 0,
  "UpperLeftY": 0,
  "Width": 0,
  "Height": 0
}
```

---

## FlipImage

Flip an image horizontally (mirror left-to-right) or vertically (mirror top-to-bottom).

**Endpoint:** `POST https://api.pdf4me.com/api/v2/FlipImage`  
**Docs:** https://docs.pdf4me.com/pdf4me-api/image/flip-image.md

> **Note:** The orientation field key is `"Jenis orientasi"` (Indonesian). Use the exact key string shown below.

### Required Parameters

| JSON Key          | Type   | Required | Allowed Values / Notes                                                   |
| ----------------- | ------ | -------- | ------------------------------------------------------------------------ |
| `docContent`      | Base64 | Yes      | Base64-encoded source image                                              |
| `docName`         | String | Yes      | Source image filename with extension                                     |
| `Jenis orientasi` | String | Yes      | `horizontal` (left-to-right mirror) or `vertical` (top-to-bottom mirror) |

### Response

```json
{ "File Content": "<base64 flipped image>" }
```

### Example Payload

```json
{
  "docContent": "<base64>",
  "docName": "photo.jpg",
  "Jenis orientasi": "horizontal"
}
```

---

## GetImageMetadata

Extract technical metadata (dimensions, format, colour depth, resolution, etc.) from an image.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/GetImageMetadata`  
**Docs:** https://docs.pdf4me.com/pdf4me-api/image/get-image-metadata.md

> **Note:** All parameter keys use Indonesian names. Use the exact key strings shown below.

### Required Parameters

| JSON Key        | Type   | Required | Allowed Values / Notes                                 |
| --------------- | ------ | -------- | ------------------------------------------------------ |
| `Nama File PDF` | String | Yes      | Source image filename with extension, e.g. `image.jpg` |
| `Konten PDF`    | Base64 | Yes      | Base64-encoded source image                            |
| `Jenis Gambar`  | String | Yes      | Image format type: `jpg`, `png`, `bmp`, `gif`, `tiff`  |

### Response

```json
{ "File Content": "<base64 metadata output>" }
```

### Example Payload

```json
{
  "Nama File PDF": "photo.jpg",
  "Konten PDF": "<base64>",
  "Jenis Gambar": "jpg"
}
```

---

## ImageExtractText

Extract text from an image using OCR (Optical Character Recognition).

**Endpoint:** `POST https://api.pdf4me.com/api/v2/ImageExtractText`  
**Docs:** https://docs.pdf4me.com/pdf4me-api/image/image-extract-text.md

### Required Parameters

| JSON Key     | Type   | Required | Notes                                                       |
| ------------ | ------ | -------- | ----------------------------------------------------------- |
| `docName`    | String | Yes      | Source image filename with extension, e.g. `scan.jpg`       |
| `docContent` | Base64 | Yes      | Base64-encoded source image (JPG, PNG, BMP, TIFF supported) |

### Response

```json
{ "File Content": "<base64 extracted text file>" }
```

### Example Payload

```json
{
  "docName": "scan.jpg",
  "docContent": "<base64>"
}
```

---

## ResizeImage

Resize an image either by a percentage factor or to specific pixel dimensions.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/ResizeImage?schemaVal=Percentange`  
**Docs:** https://docs.pdf4me.com/pdf4me-api/image/resize-image.md

### Required Parameters

| JSON Key              | Type    | Required              | Allowed Values / Notes                                                |
| --------------------- | ------- | --------------------- | --------------------------------------------------------------------- |
| `docName`             | String  | Yes                   | Source image filename with extension                                  |
| `docContent`          | Base64  | Yes                   | Base64-encoded source image                                           |
| `ImageResizeType`     | String  | Yes                   | `Percentage` — scale by percentage; `Specific` — set exact dimensions |
| `ResizePercentage`    | Decimal | Yes (Percentage mode) | Scale factor as decimal string, e.g. `"50.0"` for 50%                 |
| `Width`               | Integer | Yes (Specific mode)   | Target width in pixels                                                |
| `Height`              | Integer | Yes (Specific mode)   | Target height in pixels                                               |
| `MaintainAspectRatio` | Boolean | Yes                   | `true` to preserve proportions; `false` allows stretching             |

> For `Percentage` mode, supply `Width` and `Height` as `0`. For `Specific` mode, `ResizePercentage` can be `"0"`.

### Response

```json
{ "File Content": "<base64 resized image>" }
```

### Example Payload (percentage resize)

```json
{
  "docName": "photo.jpg",
  "docContent": "<base64>",
  "ImageResizeType": "Percentage",
  "ResizePercentage": "50.0",
  "Width": 0,
  "Height": 0,
  "MaintainAspectRatio": true
}
```

---

## RotateImageByExifData

Automatically correct image orientation by reading the embedded EXIF orientation tag and rotating accordingly.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/RotateImageByExifData`  
**Docs:** https://docs.pdf4me.com/pdf4me-api/image/rotate-image-by-exif-data.md

### Required Parameters

| JSON Key     | Type            | Required | Notes                                                  |
| ------------ | --------------- | -------- | ------------------------------------------------------ |
| `docName`    | String          | Yes      | Source image filename with extension, e.g. `photo.jpg` |
| `docContent` | String (Base64) | Yes      | Base64-encoded source image                            |

### Response

```json
{ "File Content": "<base64 orientation-corrected image>" }
```

### Example Payload

```json
{
  "docName": "photo.jpg",
  "docContent": "<base64>"
}
```

---

## RotateImage

Rotate an image by a specified angle with background colour and proportional scaling control.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/RotateImage`  
**Docs:** https://docs.pdf4me.com/pdf4me-api/image/rotate-image.md

> **Note:** All required parameter keys use Indonesian names. Use the exact key strings shown below.

### Required Parameters

| JSON Key                  | Type    | Required | Allowed Values / Notes                                                                                               |
| ------------------------- | ------- | -------- | -------------------------------------------------------------------------------------------------------------------- |
| `Nama file`               | String  | Yes      | Source image filename with extension, e.g. `image.jpg`                                                               |
| `Konten file`             | Base64  | Yes      | Base64-encoded source image                                                                                          |
| `Warna latar`             | String  | Yes      | Background colour for areas exposed after rotation: colour name (`white`, `black`, `transparent`) or hex (`#FFFFFF`) |
| `Pembesaran proporsional` | Boolean | Yes      | `true` to preserve aspect ratio; `false` to allow distortion                                                         |

### Optional Parameters

| JSON Key       | Type    | Default | Notes                                                                 |
| -------------- | ------- | ------- | --------------------------------------------------------------------- |
| `Sudut rotasi` | Integer | `0`     | Rotation angle in degrees. Positive = clockwise. Common: 90, 180, 270 |

### Response

```json
{ "File Content": "<base64 rotated image>" }
```

### Example Payload

```json
{
  "Nama file": "photo.jpg",
  "Konten file": "<base64>",
  "Warna latar": "white",
  "Pembesaran proporsional": true,
  "Sudut rotasi": 90
}
```

---

## RemoveEXIFTagsFromImage

Strip all EXIF metadata tags (GPS location, camera settings, timestamps, device info) from an image for privacy protection.

**Endpoint:** `POST https://api.pdf4me.com/api/v2/RemoveEXIFTagsFromImage`  
**Docs:** https://docs.pdf4me.com/pdf4me-api/image/remove-EXIF-tags-from-image.md

### Required Parameters

| JSON Key     | Type   | Required | Allowed Values / Notes               |
| ------------ | ------ | -------- | ------------------------------------ |
| `docContent` | Base64 | Yes      | Base64-encoded source image          |
| `docName`    | String | Yes      | Source image filename with extension |
| `imageType`  | String | Yes      | Output format: `JPG` or `PNG`        |

### Response

```json
{ "File Content": "<base64 EXIF-stripped image>" }
```

### Example Payload

```json
{
  "docContent": "<base64>",
  "docName": "photo.jpg",
  "imageType": "JPG"
}
```
