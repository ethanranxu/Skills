import sys
import zipfile
import xml.etree.ElementTree as ET

def read_excel(file_path):
    """
    Reads data from the first sheet of an .xlsx file without external dependencies.
    """
    try:
        with zipfile.ZipFile(file_path) as zf:
            # Read shared strings
            shared_strings = []
            try:
                ss_xml = zf.read('xl/sharedStrings.xml')
                ss_root = ET.fromstring(ss_xml)
                ns_ss = {'ns': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
                # Remove namespace prefix for easier searching if needed, or use specific namespace
                # Shared strings are usually in <t> tags inside <si>
                for si in ss_root.findall('.//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}si'):
                    t = si.find('.//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t')
                    if t is not None and t.text:
                        shared_strings.append(t.text)
                    else:
                        shared_strings.append("")
            except KeyError:
                # No shared strings file, possibly all inline strings or numbers
                pass

            # Read first sheet
            # Finding the first sheet path could be complex (xl/workbook.xml), 
            # but 'xl/worksheets/sheet1.xml' is standard for the first sheet.
            try:
                sheet_xml = zf.read('xl/worksheets/sheet1.xml')
            except KeyError:
                return "Error: Could not find xl/worksheets/sheet1.xml. Is this a standard .xlsx?"

            sheet_root = ET.fromstring(sheet_xml)
            ns_sheet = {'ns': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
            
            rows = []
            for row in sheet_root.findall('.//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}row'):
                row_data = []
                for cell in row.findall('.//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}c'):
                    cell_type = cell.get('t')
                    v_tag = cell.find('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}v')
                    
                    if v_tag is not None and v_tag.text:
                        val = v_tag.text
                        if cell_type == 's': # Shared string
                            try:
                                idx = int(val)
                                row_data.append(shared_strings[idx])
                            except (ValueError, IndexError):
                                row_data.append(val)
                        else:
                            row_data.append(val)
                    else:
                        row_data.append("")
                rows.append(", ".join(row_data))
                
            return "\n".join(rows)

    except Exception as e:
        return f"Error reading .xlsx file: {e}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python read_excel.py <path_to_xlsx>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    print(read_excel(file_path))
