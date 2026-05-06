import base64
import os
import requests

API_URL = "https://api.pdf4me.com/api/v2/ConvertToPdf"
HEADERS = {
    "Authorization": f"Basic {os.environ['PDF4ME_API_KEY']}",
    "Content-Type": "application/json",
}


def convert_to_pdf(input_path: str, output_path: str) -> None:
    with open(input_path, "rb") as f:
        doc_content = base64.b64encode(f.read()).decode("utf-8")

    payload = {
        "docContent": doc_content,
        "docName": "output",
        "isAsync": False,
    }

    response = requests.post(API_URL, json=payload, headers=HEADERS)
    response.raise_for_status()

    with open(output_path, "wb") as f:
        f.write(response.content)
    print(f"Saved: {output_path}")


if __name__ == "__main__":
    convert_to_pdf("sample.docx", "output.pdf")
