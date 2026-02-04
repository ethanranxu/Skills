import sys
import zipfile
import xml.etree.ElementTree as ET

def read_docx(file_path):
    """
    Reads text from a .docx file without external dependencies.
    """
    try:
        with zipfile.ZipFile(file_path) as zf:
            xml_content = zf.read('word/document.xml')
        
        root = ET.fromstring(xml_content)
        
        # Define namespaces
        ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        
        text_parts = []
        for p in root.findall('.//w:p', ns):
            paragraph_text = []
            for t in p.findall('.//w:t', ns):
                if t.text:
                    paragraph_text.append(t.text)
            text_parts.append(''.join(paragraph_text))
            
        return '\n'.join(text_parts)
    except Exception as e:
        return f"Error reading .docx file: {e}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python read_docx.py <path_to_docx>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    print(read_docx(file_path))
