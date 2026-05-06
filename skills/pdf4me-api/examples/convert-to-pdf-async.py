import base64
import os
import time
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
        "docName": os.path.basename(input_path),
        "isAsync": True,
    }

    response = requests.post(API_URL, json=payload, headers=HEADERS)
    if response.status_code != 202:
        raise RuntimeError(
            f"Expected 202, got {response.status_code}: {response.text}")

    location = response.headers["Location"]

    for _ in range(10):
        time.sleep(10)
        poll = requests.get(location, headers=HEADERS)
        if poll.status_code == 200:
            result = poll.json()
            file_bytes = base64.b64decode(result["File Content"])
            with open(output_path, "wb") as f:
                f.write(file_bytes)
            print(f"Saved: {output_path}")
            return
        elif poll.status_code != 202:
            raise RuntimeError(
                f"Polling failed: {poll.status_code} {poll.text}")

    raise TimeoutError("Conversion timed out.")


if __name__ == "__main__":
    convert_to_pdf("sample.docx", "output.pdf")
