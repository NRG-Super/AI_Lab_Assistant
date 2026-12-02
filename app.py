import streamlit as st
from sentence_transformers import SentenceTransformer

from app_paths import GUIDES_DIR, MODEL_DIR

MIN_SIMILARITY = 0.35
MAX_RESULTS = 3


@st.cache_resource
def load_model():
    return SentenceTransformer(str(MODEL_DIR), device="cpu", local_files_only=True)


@st.cache_data
def embed_passages(passages):
    return load_model().encode(passages, normalize_embeddings=True)


st.title("Offline AI Lab Assistant")
if not (MODEL_DIR / "modules.json").is_file():
    st.error("Run download_model.py once while connected to the internet.")
    st.stop()

guides = [
    (path.name, path.read_text(encoding="utf-8-sig").strip())
    for path in sorted(GUIDES_DIR.glob("*.md"))
]
guides = [(name, passage) for name, passage in guides if passage]
if not guides:
    st.info("Add a short Markdown guide to the guides folder.")
    st.stop()

with st.form("search"):
    question = st.text_input("Ask a question about an AI Lab workflow")
    submitted = st.form_submit_button("Search lab guides")

if submitted and question.strip():
    with st.spinner("Searching the lab guides…"):
        passages = [passage for _, passage in guides]
        passage_vectors = embed_passages(passages)
        question_vector = load_model().encode(question.strip(), normalize_embeddings=True)
        scores = passage_vectors @ question_vector
        matches = [
            index
            for index in scores.argsort()[::-1][:MAX_RESULTS]
            if scores[index] >= MIN_SIMILARITY
        ]

    if not matches:
        st.info("No close match in the current lab guides. Try a more specific question.")

    for index in matches:
        name, passage = guides[index]
        st.markdown(passage)
        st.caption(f"Source: {name} · Similarity: {scores[index]:.2f}")
        st.divider()
