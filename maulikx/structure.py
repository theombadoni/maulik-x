import re
from collections import Counter


def extract_structure_features(text: str) -> Counter:
    features = Counter()

    features["if"] = len(re.findall(r"\bif\b", text))
    features["for"] = len(re.findall(r"\bfor\b", text))
    features["while"] = len(re.findall(r"\bwhile\b", text))
    features["return"] = len(re.findall(r"\breturn\b", text))
    features["function_calls"] = len(re.findall(r"\b[a-zA-Z_][a-zA-Z0-9_]*\s*\(", text))
    features["braces_open"] = text.count("{")
    features["braces_close"] = text.count("}")
    features["semicolons"] = text.count(";")

    return features


def structure_similarity(text1: str, text2: str) -> float:
    f1 = extract_structure_features(text1)
    f2 = extract_structure_features(text2)

    all_keys = set(f1.keys()) | set(f2.keys())
    if not all_keys:
        return 0.0

    numerator = 0
    denominator = 0

    for key in all_keys:
        a = f1.get(key, 0)
        b = f2.get(key, 0)
        numerator += min(a, b)
        denominator += max(a, b)

    if denominator == 0:
        return 0.0

    return numerator / denominator