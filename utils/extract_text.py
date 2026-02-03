import pdfplumber
import docx

def extract_text(file):
    filename = file.name.lower()

    if filename.endswith(".pdf"):
        text = ""
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text

    elif filename.endswith(".docx"):
        doc = docx.Document(file)
        return "\n".join(p.text for p in doc.paragraphs)

    elif filename.endswith(".txt"):
        return file.read().decode("utf-8")

    else:
        return ""
