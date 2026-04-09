from typing import Dict
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from maulikx.fingerprint import fingerprint_set
from maulikx.structure import structure_similarity


def jaccard_similarity(set1, set2) -> float:
    if not set1 and not set2:
        return 1.0
    union = set1 | set2
    if not union:
        return 0.0
    return len(set1 & set2) / len(union)


def tfidf_similarity(text1: str, text2: str) -> float:
    vectorizer = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))
    matrix = vectorizer.fit_transform([text1, text2])
    score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
    return float(score)


def hybrid_similarity(text1: str, text2: str, k: int = 5, window_size: int = 4) -> Dict[str, float]:
    fp1 = fingerprint_set(text1, k=k, window_size=window_size)
    fp2 = fingerprint_set(text2, k=k, window_size=window_size)

    fingerprint_score = jaccard_similarity(fp1, fp2)
    tfidf_score = tfidf_similarity(text1, text2)
    structure_score = structure_similarity(text1, text2)

    # weighted final score
    final_score = (
        0.5 * fingerprint_score +
        0.3 * tfidf_score +
        0.2 * structure_score
    )

    return {
        "fingerprint_score": round(fingerprint_score * 100, 2),
        "tfidf_score": round(tfidf_score * 100, 2),
        "structure_score": round(structure_score * 100, 2),
        "final_score": round(final_score * 100, 2),
        "fingerprints_1": len(fp1),
        "fingerprints_2": len(fp2),
        "common_fingerprints": len(fp1 & fp2),
    }