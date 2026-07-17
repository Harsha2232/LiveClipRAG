import streamlit as st

from utils.yt import get_video_info
from utils.audio import download_audio
from models.whisper_model import transcribe_audio
from utils.save_transcript import save_transcript

from rag.chunking import chunk_text
from rag.embeddings import create_embeddings
from rag.vector_store import build_vector_db
from rag.retriever import retrieve_chunks

from sentence_transformers import SentenceTransformer
from models.gemini import ask_gemini

# -----------------------------
# Load Embedding Model
# -----------------------------
embed_model = SentenceTransformer("all-MiniLM-L6-v2")

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="LiveClipRAG",
    page_icon="🎥"
)

st.title("🎥 LiveClipRAG")
st.write("AI-Powered YouTube Live Clip Finder")

# -----------------------------
# Session State
# -----------------------------
if "chunks" not in st.session_state:
    st.session_state.chunks = None

if "index" not in st.session_state:
    st.session_state.index = None

# -----------------------------
# YouTube URL
# -----------------------------
youtube_url = st.text_input("Enter YouTube Video or Live Stream URL")

# -----------------------------
# Process Video
# -----------------------------
if st.button("Process Video"):

    if youtube_url:

        info = get_video_info(youtube_url)

        st.success("Video Loaded Successfully!")

        if info.get("thumbnail"):
            st.image(info["thumbnail"])

        st.subheader("Title")
        st.write(info.get("title"))

        st.subheader("Channel")
        st.write(info.get("uploader"))

        st.subheader("Duration")

        if info.get("duration"):
            st.write(f"{info['duration']} seconds")
        else:
            st.write("Live Stream")

        # Download Audio
        st.info("Downloading Audio...")
        audio_file = download_audio(youtube_url)
        st.success("Audio Downloaded Successfully!")

        # Transcript
        st.info("Generating Transcript...")
        transcript = transcribe_audio(audio_file)
        st.success("Transcript Generated!")

        st.subheader("Transcript")
        st.write(transcript)

        # Save Transcript
        transcript_file = save_transcript(
            info["title"],
            transcript
        )

        st.success("Transcript Saved Successfully!")
        st.write(transcript_file)

        # Chunking
        st.info("Chunking Transcript...")

        chunks = chunk_text(transcript)

        st.success("Transcript Chunked Successfully!")

        st.write(f"Total Chunks: {len(chunks)}")

        for i, chunk in enumerate(chunks):
            st.subheader(f"Chunk {i+1}")
            st.write(chunk)

        # Embeddings
        st.info("Creating Embeddings...")

        embeddings = create_embeddings(chunks)

        st.success("Embeddings Created!")

        # Vector DB
        index = build_vector_db(embeddings)

        st.success("Vector Database Ready!")

        # Save in Session
        st.session_state.chunks = chunks
        st.session_state.index = index

    else:
        st.error("Please enter a YouTube URL.")

# -----------------------------
# Ask Question
# -----------------------------
if (
    st.session_state.chunks is not None
    and st.session_state.index is not None
):

    st.divider()

    st.subheader("Ask a Question")

    question = st.text_input("Ask anything about this video")

    if question:

        query_embedding = embed_model.encode(question)

        results = retrieve_chunks(
            query_embedding,
            st.session_state.index,
            st.session_state.chunks
        )

        st.subheader("Relevant Chunks")

        context = "\n\n".join(results)

        for chunk in results:
            st.write(chunk)

        st.subheader("Answer")

        answer = ask_gemini(context, question)

        st.success(answer)