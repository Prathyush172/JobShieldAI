"""
Text Processing Utilities - File Extraction Functions
Handles extraction of text from PDF and DOCX files
"""

import io
from PyPDF2 import PdfReader
from docx import Document


def extract_text_from_pdf(file_content):
    """
    Extract text from PDF file
    
    Args:
        file_content: File content (bytes or file-like object)
    
    Returns:
        str: Extracted text
    """
    try:
        # If it's bytes, wrap in BytesIO
        if isinstance(file_content, bytes):
            file_content = io.BytesIO(file_content)
        
        reader = PdfReader(file_content)
        text = ""
        
        for page in reader.pages:
            text += page.extract_text() + "\n"
        
        return text.strip()
    except Exception as e:
        raise Exception(f"Failed to extract text from PDF: {str(e)}")


def extract_text_from_docx(file_content):
    """
    Extract text from DOCX file
    
    Args:
        file_content: File content (bytes or file-like object)
    
    Returns:
        str: Extracted text
    """
    try:
        # If it's bytes, wrap in BytesIO
        if isinstance(file_content, bytes):
            file_content = io.BytesIO(file_content)
        
        doc = Document(file_content)
        text = ""
        
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        
        return text.strip()
    except Exception as e:
        raise Exception(f"Failed to extract text from DOCX: {str(e)}")


def extract_text_from_file(file_path_or_content, file_type=None):
    """
    Extract text from a file based on its type
    
    Args:
        file_path_or_content: File path or content
        file_type: File extension (pdf, docx, txt)
    
    Returns:
        str: Extracted text
    """
    if file_type == 'pdf':
        return extract_text_from_pdf(file_path_or_content)
    elif file_type == 'docx':
        return extract_text_from_docx(file_path_or_content)
    elif file_type == 'txt':
        if isinstance(file_path_or_content, bytes):
            return file_path_or_content.decode('utf-8')
        return file_path_or_content
    else:
        raise ValueError(f"Unsupported file type: {file_type}")
