import streamlit as st

from maulikx.extractor import extract_text_from_uploaded_file
from maulikx.normalize import normalize_code
from maulikx.similarity import hybrid_similarity
from maulikx.report import build_summary, classify_similarity


st.set_page_config(page_title="MAULIK-X", layout="wide")

st.title("MAULIK-X")
st.subheader("Explainable Multi-Layer Code Similarity Engine")

st.write(
    "Upload two source code files. MAULIK-X compares them using "
    "normalization, fingerprinting, TF-IDF similarity, and structural analysis."
)

col1, col2 = st.columns(2)

with col1:
    file1 = st.file_uploader("Upload File 1", type=["c", "cpp", "py", "java", "txt"], key="f1")

with col2:
    file2 = st.file_uploader("Upload File 2", type=["c", "cpp", "py", "java", "txt"], key="f2")

st.markdown("### Settings")
k = st.slider("K-gram size", min_value=3, max_value=10, value=5)
window_size = st.slider("Winnowing window size", min_value=2, max_value=8, value=4)

if st.button("Compare Files"):
    if not file1 or not file2:
        st.error("Please upload both files.")
    else:
        try:
            text1_raw = extract_text_from_uploaded_file(file1)
            text2_raw = extract_text_from_uploaded_file(file2)

            text1_norm = normalize_code(text1_raw)
            text2_norm = normalize_code(text2_raw)

            result = hybrid_similarity(text1_norm, text2_norm, k=k, window_size=window_size)
            label = classify_similarity(result["final_score"])

            st.markdown("## Result")
            st.metric("Final Similarity", f"{result['final_score']}%")
            st.write(f"**Classification:** {label}")

            c1, c2, c3 = st.columns(3)
            c1.metric("Fingerprint Similarity", f"{result['fingerprint_score']}%")
            c2.metric("TF-IDF Similarity", f"{result['tfidf_score']}%")
            c3.metric("Structural Similarity", f"{result['structure_score']}%")

            st.markdown("### Fingerprint Details")
            d1, d2, d3 = st.columns(3)
            d1.metric("File 1 Fingerprints", result["fingerprints_1"])
            d2.metric("File 2 Fingerprints", result["fingerprints_2"])
            d3.metric("Common Fingerprints", result["common_fingerprints"])

            st.markdown("### Summary")
            st.text(build_summary(result))

            st.markdown("### Normalized Code Preview")
            p1, p2 = st.columns(2)
            with p1:
                st.text_area("Normalized File 1", text1_norm[:4000], height=300)
            with p2:
                st.text_area("Normalized File 2", text2_norm[:4000], height=300)

        except Exception as e:
            st.error(f"Error: {str(e)}")