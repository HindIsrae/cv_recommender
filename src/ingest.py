import pdfplumber, docx, pathlib, re

def read_docx(path):
    doc = docx.Document(path)
    return "\n".join(p.text for p in doc.paragraphs)

def read_pdf(path):
    with pdfplumber.open(path) as pdf:
        return "\n".join(page.extract_text() or "" for page in pdf.pages)

def to_text(path: pathlib.Path) -> str:
    ext = path.suffix.lower()
    if ext == ".pdf":  return read_pdf(path)
    if ext in {".docx", ".doc"}: return read_docx(path)
    if ext in {".txt", ".md"}: return path.read_text(encoding="utf-8")
    raise ValueError(f"Unsupported {ext}")

# Example batch read
def load_corpus(folder="data/cvs"):
    return {p.stem: to_text(p) for p in pathlib.Path(folder).glob("*")}
