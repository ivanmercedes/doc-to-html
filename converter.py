import mammoth

def convert_docx_to_html(docx_path):
    """
    Converts a .docx file to HTML.
    
    Args:
        docx_path (str): The path to the .docx file.
        
    Returns:
        str: The generated HTML string.
        
    Raises:
        Exception: If conversion fails.
    """
    try:
        with open(docx_path, "rb") as docx_file:
            result = mammoth.convert_to_html(docx_file)
            html = result.value # The generated HTML
            messages = result.messages # Any messages, such as warnings during conversion
            
            # Simple message logging could be added here if needed
            for message in messages:
                print(f"Mammoth warning: {message}")
            
            # Add line breaks for readability
            # Replace closing tags of block elements with the tag + newline
            import re
            html = re.sub(r'(</(p|h[1-6]|ul|ol|div|blockquote)>)', r'\1\n', html)
                
            return html
    except Exception as e:
        raise Exception(f"Error converting file: {str(e)}")
