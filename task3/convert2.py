from docx import Document
import json
import sys
import os

def docx_to_json(file_path):
    # 1. check that the file exists - to avoid PackageNotFound, LBYL
    if not os.path.exists(file_path):
        print(f"Error: The file '{file_path}' does not exist.")
        return
    # 2. save document in a variable, open and read each paragraph
    doc = Document(file_path)
    content = "\n".join([para.text for para in doc.paragraphs])
    #content = {"paragraphs": [para.text for para in doc.paragraphs if para.text.strip()]}

    output_path = file_path.replace(".docx", ".json")
    with open(output_path, "w") as f:
        #json.dump(content, f, indent=4)
        f.write(content)

    print(f"Success! Converted data and created a file with a location: {output_path}")

if __name__ == "__main__":
    if(len(sys.argv)) < 2:
        print("Usage: py convert.py <path_to_docx>")
    else:
        docx_to_json(sys.argv[1])