# Local AI PDF Chatbot (RAG)

A fully local, privacy-first chatbot that allows you to interact with your PDF documents using Retrieval-Augmented Generation (RAG). Built with Streamlit, FAISS, Sentence Transformers, and Ollama, it solves the problem of querying private documents without sending sensitive data to external APIs. Perfect for researchers, students, and professionals who need fast, secure, and accurate local document analysis.

[![Build Status](https://img.shields.io/badge/build-passing-brightgreen.svg)]()
[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)]()
[![Streamlit App](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)]()

## Table of Contents

- [Visual Elements](#visual-elements)
- [Installation Instructions](#installation-instructions)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

## Visual Elements

> **TODO**: Replace the placeholders below with actual project assets.

### Application Screenshot
<!-- ![App Screenshot](docs/screenshot.png) -->

### GIF Demonstration
<!-- ![App Demo](docs/demo.gif) -->

### Architecture Diagram
<!-- ![Architecture Diagram](docs/architecture.png) -->

## Installation Instructions

Follow these step-by-step instructions to set up the project locally.

### Prerequisites

- Python 3.10 or higher
- [Ollama](https://ollama.com/) installed and running locally. You will need to pull the Llama 3 model:
  ```bash
  ollama run llama3
  ```

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/rag-4.git
cd rag-4
```

### 2. Environment setup

It is recommended to use a virtual environment:

```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Database setup (Data Ingestion)

Before running the application, you need to ingest some PDF documents and create the FAISS vector database. Place your PDF files in the `data/` directory (create it if it doesn't exist), and then run the data preparation script:

```bash
mkdir data
# Add your PDFs to the data directory, then run:
python scripts/prepare_data.py
```

### 5. Running locally

Start the Streamlit application:

```bash
streamlit run app/main.py
```

Open your browser to `http://localhost:8501` to use the application.

## Usage

1. **Upload / Place PDFs**: Put your target PDF files into the `data` folder.
2. **Process Documents**: Run `python scripts/prepare_data.py` to chunk the text and generate embeddings.
3. **Start Chatting**: Launch the Streamlit app and ask questions based on the contents of your documents. The application will retrieve relevant chunks and use Llama 3 to generate a coherent answer.

## Project Structure

```
rag-4/
├── app/                  # Streamlit frontend and RAG pipeline execution
│   ├── generator.py      # LLM generation using Ollama
│   ├── main.py           # Streamlit UI
│   ├── rag_pipeline.py   # End-to-end RAG orchestrator
│   ├── reranker.py       # Cross-encoder for reranking retrieved chunks
│   └── retriever.py      # FAISS vector similarity search
├── data/                 # Directory for storing source PDF documents
├── embeddings/           # Saved FAISS index and chunk metadata
├── eval/                 # Evaluation scripts for RAG performance
├── ingestion/            # Document loading, chunking, and embedding logic
├── scripts/              # Utility scripts (e.g., prepare_data.py)
└── requirements.txt      # Python dependencies
```

## Contributing

Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

Distributed under the MIT License. See `LICENSE` for more information.
