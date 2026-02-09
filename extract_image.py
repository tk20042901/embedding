from docx2python import docx2python
from pathlib import Path
import shutil
import os
import re


def reset_folder(folder_path):
    if os.path.exists(folder_path):
        try:
            shutil.rmtree(folder_path)
            os.makedirs(folder_path)
        except OSError as e:
            print(f"Error removing folder '{folder_path}': {e}")
def extract_image(docx_path, output_folder):
    with docx2python(docx_path,output_folder) as docx_content:
        return docx_content.text

def extract_text(docx_path):
    with docx2python(docx_path) as docx_content:
        text_content = docx_content.text
        for image_name in docx_content.images.keys():
            placeholder = f"----{image_name}----"
            replacement = f" [Visual content: {image_name}] " 
            text_content = text_content.replace(placeholder, replacement)
        return text_content

def clean_text(text):
    text = re.sub(r'\n+', '\n', text)
    
    text = re.sub(r'[^\S\r\n]+', ' ', text)
    
    return text.strip()