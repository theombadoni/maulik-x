import re


KEYWORDS = {
    "auto", "break", "case", "char", "const", "continue", "default", "do",
    "double", "else", "enum", "extern", "float", "for", "goto", "if", "int",
    "long", "register", "return", "short", "signed", "sizeof", "static",
    "struct", "switch", "typedef", "union", "unsigned", "void", "volatile",
    "while", "class", "public", "private", "protected", "import", "from",
    "def", "print", "main", "include", "printf", "scanf", "string", "bool",
    "true", "false", "None", "True", "False", "elif", "in", "range", "and",
    "or", "not", "try", "except", "finally", "new", "delete", "using",
    "namespace", "this", "super"
}


def remove_comments(text: str) -> str:
    # Remove C/C++/Java single-line comments
    text = re.sub(r"//.*", "", text)

    # Remove Python comments
    text = re.sub(r"#.*", "", text)

    # Remove block comments
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL)

    return text


def normalize_literals(text: str) -> str:
    # Replace string literals
    text = re.sub(r'"([^"\\]|\\.)*"', " STR ", text)

    # Replace char literals
    text = re.sub(r"'([^'\\]|\\.)*'", " CHR ", text)

    # Replace numbers
    text = re.sub(r"\b\d+(\.\d+)?\b", " NUM ", text)

    return text


def normalize_identifiers(text: str) -> str:
    """
    Replace non-keyword identifiers with ID.
    Example: totalSum -> ID
    """
    token_pattern = r"\b[a-zA-Z_][a-zA-Z0-9_]*\b"

    def repl(match):
        word = match.group(0)
        if word in KEYWORDS:
            return word
        return "ID"

    return re.sub(token_pattern, repl, text)


def collapse_whitespace(text: str) -> str:
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def normalize_code(text: str) -> str:
    text = remove_comments(text)
    text = normalize_literals(text)
    text = normalize_identifiers(text)
    text = collapse_whitespace(text)
    return text