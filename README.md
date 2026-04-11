<!-- <div align="center"> -->
<div align="center">

```mermaid
graph TD
    %% Styling for a premium look in Mermaid
    classDef user fill:#2563eb,stroke:#3b82f6,color:#fff,stroke-width:2px;
    classDef core fill:#7c3aed,stroke:#8b5cf6,color:#fff,stroke-width:4px;
    classDef session fill:#db2777,stroke:#ec4899,color:#fff,stroke-width:2px;

    subgraph "User Identity & Preferences"
        A[User Interests]:::user
        B[Personalization Data]:::user
        C[Cognitive Map]:::user
    end

    subgraph "ContextBridge Memory Engine"
        D((<b>Core Graph</b>)):::core
        E[Data Extraction]:::core
        F[Context Flow]:::core
    end

    subgraph "Knowledge Retrieval"
        G[Session 01: Summary]:::session
        H[Session 02: Analysis]:::session
        I[Session 03: Insights]:::session
    end

    A & B & C -.-> E
    E --> D
    D <--> F
    F -.-> G & H & I


 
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
```

---

## 🏃 Getting Started

### 1. Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd contextbridge/backend
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Initialize the environment:
   ```bash
   cp .env.example .env
   ```
4. Start the server:
   ```bash
   python3 -m uvicorn app.main:app --reload
   ```
   *The API will be available at `http://localhost:8000`. Documentation at `/docs`.*

### 2. Extension Installation
1. Open Chrome and go to `chrome://extensions/`.
2. Enable **Developer mode**.
3. Click **Load unpacked** and select the `/contextbridge/extension` directory.
4. Open any ChatGPT conversation—ContextBridge will automatically begin capturing state.

---

## 📂 Project Structure

```text
.
├── contextbridge/
│   ├── backend/          # FastAPI server & logic
│   │   ├── app/
│   │   │   ├── services/ # Memory, Retrieval, & Prompt logic
│   │   │   ├── routers/  # API entry points
│   │   │   └── models/   # DB Schemas
│   └── extension/        # Chrome Extension source
│       ├── sidepanel/    # Dashboard UI
│       └── content.js    # Scraper logic
├── assets/               # README branding & visuals
└── contextbridge.db      # Default SQLite database
```

---

## 🔮 Future Roadmap

- [ ] **Semantic Search**: Transition to Vector embeddings (pgvector) for nuanced retrieval.
- [ ] **LLM-Based Extraction**: Integration with OpenAI/Claude for high-fidelity memory capture.
- [ ] **Multi-Platform Support**: Expanding to Claude.ai and Gemini web interfaces.
- [ ] **Encrypted Storage**: End-to-end encryption for sensitive user memories.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

<div align="center">
  Built with ❤️ for the future of agentic memory.
</div>
