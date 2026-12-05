"""
Backend: konversi file ke Markdown menggunakan MarkItDown.
Tidak ada dependensi Streamlit di sini — murni logic.
"""

import os
from markitdown import MarkItDown


def convert_to_markdown(input_path: str) -> str:
    """
    Konversi file di input_path menjadi string Markdown.

    Args:
        input_path: path file yang akan dikonversi (pdf, docx, pptx, xlsx, html, dll.)

    Returns:
        Konten Markdown sebagai string.
    """
    converter = MarkItDown()
    result = converter.convert(input_path)
    
    return result.markdown


def convert_to_markdown_file(input_path: str, output_path: str) -> str:
    """
    Konversi file dan tulis hasilnya langsung ke file .md.

    Returns:
        Path file output.
    """
    md_content = convert_to_markdown(input_path)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(md_content)
    return output_path