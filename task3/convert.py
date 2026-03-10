# simple file converter
from docx import Document
import json

def docx_to_json(file_path):
    doc = Document(file_path)
    content = {"paragraphs": [para.text for para in doc.paragraphs if para.text.strip()]}

    with open(file_path.replace(".docx", ".json"), "w") as f:
        json.dump(content, f, indent=4)

if __name__ == "__main__":
    docx_to_json(r"C:\Projects\Python_learning\test_tasks1\task3\tests.docx")
