import os

ALLOWED_EXTENSIONS = {".pdf", ".txt", ".docx", ".csv"}

def is_allowed_file(filename: str) -> bool:
    ext = os.path.splitext(filename)[1].lower()
    return ext in ALLOWED_EXTENSIONS
