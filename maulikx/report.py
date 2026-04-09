def classify_similarity(score: float) -> str:
    if score >= 75:
        return "High Similarity"
    if score >= 45:
        return "Moderate Similarity"
    return "Low Similarity"


def build_summary(result: dict) -> str:
    label = classify_similarity(result["final_score"])

    summary = (
        f"Final Similarity: {result['final_score']}%\n"
        f"Classification: {label}\n"
        f"Fingerprint Similarity: {result['fingerprint_score']}%\n"
        f"TF-IDF Similarity: {result['tfidf_score']}%\n"
        f"Structural Similarity: {result['structure_score']}%\n"
        f"Common Fingerprints: {result['common_fingerprints']}\n"
    )
    return summary