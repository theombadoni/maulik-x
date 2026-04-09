from pathlib import Path


def extract_text_from_uploaded_file(uploaded_file) -> str:
    """
    Reads text content from a Streamlit uploaded file.
    Supports plain text/code files.
    """
    suffix = Path(uploaded_file.name).suffix.lower()

    allowed = {".c", ".cpp", ".py", ".java", ".txt"}
    if suffix not in allowed:
        raise ValueError(f"Unsupported file type: {suffix}")

    raw = uploaded_file.read()

    # Decode safely
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("latin-1", errors="ignore")