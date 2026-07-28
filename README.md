# 🎥 LiveClipRAG

An AI-powered YouTube Video Question Answering System using Retrieval-Augmented Generation (RAG). The application downloads a YouTube video's audio, generates a transcript using Whisper, creates embeddings, stores them in a vector database, and answers user questions using Google's Gemini model.

---

##  Features

- Download audio from YouTube videos
- Automatic speech-to-text using Whisper
- Save generated transcripts
- Split transcripts into chunks
- Generate semantic embeddings
- Store embeddings in a FAISS vector database
- Retrieve the most relevant transcript chunks
- Answer questions using Gemini AI
- Simple Streamlit interface

---

## 🛠 Tech Stack

- Python
- Streamlit
- Whisper
- yt-dlp
- Sentence Transformers
- FAISS
- Google Gemini API
- NumPy

---

## Project Structure

```text
LiveClipRAG/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
│
├── models/
│   ├── whisper_model.py
│   └── gemini.py
│
├── rag/
│   ├── chunking.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── retriever.py
│
├── utils/
│   ├── yt.py
│   ├── audio.py
│   └── save_transcript.py
│
├── transcripts/
├── temp/
├── vector_db/
└── images/
    ├── home.png
    ├── video_loaded.png
    ├── transcript.png
    ├── chunks.png
    └── answer.png
```

---

##  Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into the project directory

```bash
cd LiveClipRAG
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

##  How It Works

1. Enter a YouTube video URL.
2. Download the audio.
3. Generate a transcript using Whisper.
4. Split the transcript into chunks.
5. Create embeddings for each chunk.
6. Store embeddings in a FAISS vector database.
7. Ask a question.
8. Retrieve relevant transcript chunks.
9. Generate an answer using Gemini AI.

---

## Screenshots

### Home Page

![Home](images/home.png)

### Video Loaded

![Video Loaded](images/video_loaded.png)

### Transcript Generation

![Transcript](images/transcript.png)

### Retrieved Chunks

![Chunks](images/chunks.png)

### Answer Generated

![Answer](images/answer.png)

---

##  Future Enhancements

- Timestamp-based clip retrieval
- Multi-language support
- Chat history
- Transcript summarization
- Keyword extraction
- Translation support
- ChromaDB integration
- Cloud deployment

---

##  Authors

Harsha Vardhan
Sahitya

---

## 📄 License

This project is created for educational and portfolio purposes.
