<div align="center">
  # ContextBridge 🧠
  **Connecting your AI conversations with persistent, intelligent memory.**

  [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
  [![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/)
  [![Chrome Extension](https://img.shields.io/badge/Chrome-Extension-4285F4?style=flat&logo=google-chrome)](https://developer.chrome.com/docs/extensions/)
  [![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat&logo=python)](https://www.python.org/)

  [Features](#-features) | [System Flow](#-system-flow) | [Getting Started](#-getting-started) | [Future Roadmap](#-future-roadmap)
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

## 🛠️ Tech Stack

| Layer | Technology | Role |
| :--- | :--- | :--- |
| **Backend** | Python / FastAPI | Core logic, REST API, & Processing |
| **Database** | PostgreSQL / SQLite | Persistent storage |
| **Frontend** | Manifest V3 / Vanilla JS | Chrome extension & Side Panel |
| **Logic** | Rule-Based Regex | Memory extraction |

---

## 🔄 System Flow

```mermaid
graph TD
    subgraph Browser [Chrome Browser]
        A[ChatGPT Interface] -->|DOM Change| B[Content Script]
        B -->|Message Sync| C[Extension Hub]
        G[Side Panel] -->|Fetch| H[Context View]
    end

    subgraph Server [FastAPI Backend]
        C -->|POST /messages| D[Logic Engine]
        D -->|Extract| E[Memory Service]
        D -->|Summarize| F[Summarizer]
        E -->|Store| DB[(Database)]
        F -->|Store| DB
    end

    subgraph Retrieval [Retrieval Loop]
        A -->|User Query| B
        C -->|GET /retrieve| R[Retriever]
        DB --> R
        R -->|Ranked Context| P[Prompt Builder]
        P -->|Injected Prompt| A
    end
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
