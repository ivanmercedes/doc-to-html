from fastapi.testclient import TestClient
from api import app
import os

client = TestClient(app)

def test_convert_endpoint():
    file_path = "example.docx"
    if not os.path.exists(file_path):
        print(f"Skipping test: {file_path} not found.")
        return

    with open(file_path, "rb") as f:
        response = client.post("/convert", files={"file": ("example.docx", f, "application/vnd.openxmlformats-officedocument.wordprocessingml.document")})
    
    if response.status_code == 200:
        print("API Test Passed: Status code 200")
        json_response = response.json()
        if "html" in json_response and "</p>\n" in json_response["html"]:
             print("API Test Passed: HTML content returned with newlines.")
        else:
             print("API Test Failed: HTML content missing or verification failed.")
             print(f"Response keys: {json_response.keys()}")
    else:
        print(f"API Test Failed: Status code {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    test_convert_endpoint()
