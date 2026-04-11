<div align="center">
  <img src="assets/banner.png" alt="ContextBridge Banner" width="800">

  # ContextBridge 🧠
  **Connecting your AI conversations with persistent, intelligent memory.**

  [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
  [![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/)
  [![Chrome Extension](https://img.shields.io/badge/Chrome-Extension-4285F4?style=flat&logo=google-chrome)](https://developer.chrome.com/docs/extensions/)
  [![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat&logo=python)](https://www.python.org/)

  [Features](#-features) | [Architecture](#-architecture) | [Getting Started](#-getting-started) | [Future Roadmap](#-future-roadmap)
</div>

---

## 📽️ Overview

ContextBridge is a production-quality, memory-augmented system designed to bridge the gap between ephemeral chat sessions and persistent AI knowledge. By silently capturing and organizing "memories" from your conversations (like personal preferences and project context), it ensures your LLM assistants always have the right context at their fingertips.

---

## 🚀 Features

### 🔍 Intelligent Memory Engine
*   **Automated Extraction**: Passively identifies user preferences, projects, and facts using rule-based pattern matching.
*   **Weighted Retrieval**: A sophisticated ranking system (70% Importance / 30% Recency) with keyword-based boosting.
*   **Stateful Summarization**: Automatically generates session summaries to maintain context over long-running conversations.
*   **Prompt Engineering**: Constructs token-efficient system blocks ready for seamless injection into any LLM prompt.

### 🛰️ Chrome Extension
*   **Real-Time Capture**: Background scraping of ChatGPT sessions using high-performance `MutationObserver` logic.
*   **Premium Side Panel**: A modern, glassmorphic UI built with macOS-inspired aesthetics for viewing and pinning memories.
*   **Silent Synchronization**: Deduplicates and syncs messages across multiple browser sessions without interrupting your flow.

---

## 🛠️ Architecture


<div align="center">

```mermaid
graph LR

%% ONLY colors changed
classDef user fill:#e5e7eb,stroke:#a78bfa,color:#111,stroke-width:1px;
classDef core fill:#e5e7eb,stroke:#8b5cf6,color:#111,stroke-width:2px;
classDef session fill:#ede9fe,stroke:#a78bfa,color:#111,stroke-width:1px;

subgraph U["User Identity & Preferences"]
    A[User Interests]:::user
    B[Personalization]:::user
    C[Cognitive Map]:::user
end

subgraph M["ContextBridge Memory"]
    E[Data Extraction]:::core
    D((Core Graph)):::core
    F[Context Flow]:::core
end

subgraph K["Knowledge Retrieval"]
    G[Session 01]:::session
    H[Session 02]:::session
    I[Session 03]:::session
end

A --> E
B --> E
C --> E

E --> D
D --> F

F --> G
F --> H
F --> I
```
</div>

ContextBridge is built on a modern, decoupled architecture designed for speed and reliability.

| Layer | Technology | Role |
| :--- | :--- | :--- |
| **Backend** | Python / FastAPI | Core logic, REST API, & Processing |
| **Database** | PostgreSQL / SQLite | Persistent storage for memories & messages |
| **Frontend** | Manifest V3 / Vanilla JS | Chrome extension & Side Panel UI |
| **Styling** | Vanilla CSS | Premium Glassmorphic design system |

```mermaid
graph LR
    A[ChatGPT UI] -->|MutationObserver| B[Content Script]
    B -->|REST API| C[FastAPI Backend]
    C -->|SQLAlchemy| D[(SQLite/Postgres)]
    C -->|Retriever Service| E[Prompt Builder]
    E -->|Context Injection| A

---

## 🏃 Getting Started

### 1. Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Initialize the environment:
   ```bash
   echo "DATABASE_URL=sqlite:///./db/contextbridge.db" > .env
   ```
4. Start the server:
   ```bash
   python3 -m uvicorn app.main:app --reload
   ```
   *The API will be available at `http://localhost:8000`. Documentation at `/docs`.*

### 2. Extension Installation
1. Open Chrome and go to `chrome://extensions/`.
2. Enable **Developer mode**.
3. Click **Load unpacked** and select the `/extension` directory.
4. Open any ChatGPT conversation—ContextBridge will automatically begin capturing state.

---

## 📂 Project Structure

```text
.
├── backend/              # FastAPI server & logic
│   ├── app/
│   │   ├── core/         # DB & CRUD
│   │   ├── services/     # Memory, Retrieval, & Prompt logic
│   │   ├── routers/      # API entry points
│   │   └── models/       # DB Schemas
├── extension/            # Chrome Extension source
│   ├── src/              # Logic & UI
│   └── manifest.json
├── db/                   # Database storage
├── Dockerfile            # Production build
└── README.md             # This file
```

---

## 🔮 Future Scope

- [ ] **Vector Embeddings**: Transition to semantic search (pgvector) for more nuanced memory retrieval.
- [ ] **LLM Extraction**: Integrate OpenAI/Claude APIs for high-fidelity, autonomous memory detection.
- [ ] **Multi-Platform**: Support for Claude.ai, Gemini, and local LLM interfaces (Ollama).
- [ ] **Privacy First**: Implement client-side encryption for secure, locally-owned memory storage.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

<div align="center">
  Built with ❤️ for the future of agentic memory.
</div>
