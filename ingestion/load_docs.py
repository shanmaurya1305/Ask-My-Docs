from pathlib import Path

def load_text_files(folder_path):
    docs = []
    for file in Path(folder_path).glob("*.txt"):
        with open(file, "r", encoding="utf-8") as f:
            docs.append({
                "text": f.read(),
                "source": file.name
            })
    return docs