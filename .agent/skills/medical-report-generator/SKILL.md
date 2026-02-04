---
name: medical-report-generator
description: Generates a new medical patient experience report based on a specific reference style and new input data. Use this skill when the user provides new data and asks for a report that matches their previous report's style.
---

# Medical Report Generator

This skill generates a medical experience analysis report by strictly following the structure, tone, and formatting of a reference report.

## Usage

**Trigger:** "Write a new medical report based on this data..." or "仿照旧报告写一份新报告..."

## Instructions

1.  **Read the Data**:
    -   If the user provides text directly, analyze it.
    -   If the user provides an **Excel file path** (ends in `.xlsx`), execute: `python scripts/read_excel.py "<path>"` and use the output as data.
    -   If the user provides a **Word file path** (ends in `.docx`), execute: `python scripts/read_docx.py "<path>"` and use the output as the style guide or data (depending on context).

2.  **Read the Style Guide**:
    -   If valid, refer to `references/style-guide.md`.
    -   **Optimization**: If the user provides a `.docx` file path for the style guide in the prompt, ignore `style-guide.md` and use the content extracted from that file.

3.  **Generate Report (Word Document)**:
    -   **Action**: Do **NOT** write the report text directly in the chat.
    -   **Action**: Instead, write a **Python script** (`generate_report_{timestamp}.py`) to generate the report as a `.docx` file.
    -   **Script Requirements**:
        1.  **Imports**: Use `pandas` for data, `matplotlib.pyplot` for charts, and `docx` (python-docx) for the document.
        2.  **Chart Setup**: Import and run `scripts.chart_utils.configure_chinese_font()` to ensure Chinese characters display correctly in charts.
        3.  **Data Processing**: Read the Excel file using pandas. Calculate the key metrics needed for the report.
        4.  **Visualization**: Generate relevant charts (e.g., Bar charts for department comparison, Line charts for trends) based on the data. Save them as temporary image files (e.g., `temp_chart_1.png`).
        5.  **Document Construction**:
            -   Initialize a `docx.Document`.
            -   **Clone Structure**: Add headings and paragraphs that mirror the **Style Guide's** structure exactly.
            -   **Insert Text**: Use the analysis text you would have written, but insert it programmatically into the paragraphs. Replace old numbers/dates with the new data.
            -   **Insert Charts**: Insert the saved chart images into the document at appropriate locations (matching the style guide's placeholders).
        6.  **Save**: Save the document (e.g., `Medical_Report_Q4.docx`).
    -   **Execution**: After writing the script, **run it** using `python generate_report_{timestamp}.py`.
    -   **Final Output**: Tell the user the report has been generated and provide the path.

## References

-   [Style Guide](references/style-guide.md): The "Old Report" acting as the template.
