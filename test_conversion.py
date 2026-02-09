import os
import converter

def test_conversion():
    docx_path = "example.docx"
    if not os.path.exists(docx_path):
        print(f"Error: {docx_path} not found.")
        return

    try:
        html = converter.convert_docx_to_html(docx_path)
        print("Conversion successful!")
        print("-" * 20)
        print(html[:500] + "...") # Print first 500 chars
        print("-" * 20)
        
        # Simple check for HTML tags
        if "<p>" in html and "</p>" in html:
            print("Test Passed: Basic HTML structure found.")
        else:
            print("Test Failed: HTML tags not found.")

        # Check for newlines
        if "</p>\n" in html:
             print("Test Passed: Newlines found after paragraphs.")
        else:
             print("Test Failed: No newlines found after paragraphs.")
            
    except Exception as e:
        print(f"Test Failed with error: {e}")

if __name__ == "__main__":
    test_conversion()
