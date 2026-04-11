# ContextBridge 🧠

ContextBridge is a production-quality, memory-augmented system for AI chat applications. It automatically captures, extracts, and organizes user memories from conversations to provide persistent, intelligent context for LLM-powered assistants.

---

## 🚀 Features

### 🔍 Memory Engine
- **Automated Extraction**: Passively identifies user preferences, projects, and facts using rule-based pattern matching.
- **Intelligent Summarization**: Automatically generates concise session summaries every 10 messages to maintain conversational state.
- **Deterministic Retrieval**: A weighted ranking system (70% Importance / 30% Recency) that identifies the most relevant context for new queries.
- **Prompt Construction**: Formats retrieved data into compact, token-efficient blocks ready for LLM injection.

### 🛰️ Chrome Extension
- **Real-Time Capture**: Silently scrapes ChatGPT conversations using a `MutationObserver`.
- **Premium Side Panel**: A modern, glassmorphic UI to view, pin, and manage your memories directly within your browser.
- **Automatic Sync**: Deduplicates and syncs messages across multiple sessions without user intervention.

---

## 🛠️ Architecture

- **Backend**: FastAPI (Python)
- **Database**: PostgreSQL (via SQLAlchemy ORM, default to SQLite for MVP)
- **Frontend**: Chrome Extension (Manifest V3, Vanilla JS/CSS)
- **Design**: Premium Glassmorphic UI with macOS-inspired aesthetics.

---

## 🏃 Getting Started

### 1. Backend Setup
```bash
# Navigate to backend
cd contextbridge/backend

# Install dependencies
pip install -r requirements.txt

# Run the server
python3 -m uvicorn app.main:app --reload
```
The server will be available at `http://localhost:8000`. You can explore the API via `/docs`.

### 2. Chrome Extension Setup
1. Open Chrome and navigate to `chrome://extensions/`.
2. Enable **Developer mode** (top right toggle).
3. Click **Load unpacked**.
4. Select the `contextbridge/extension` directory from this repository.
5. Open ChatGPT and look for the **ContextBridge Sidebar** in your extensions panel!

---

## 📂 Project Structure

```text
contextbridge/
  backend/            # FastAPI application
    app/
      models.py       # SQLAlchemy database models
      schemas.py      # Pydantic validation schemas
      crud.py         # Database operations
      services/       # Extraction, Retrieval, & Prompt logic
      routers/        # API Endpoints
  extension/          # Chrome Extension
    manifest.json     # Extension configuration
    content.js        # DOM scraping logic
    sidepanel.html    # Sidebar UI
    styles.css        # Premium Glassmorphic styling
```

---

## 🔮 Future Roadmap
- **LLM-Based Extraction**: Replace regex rules with OpenAI/Claude for nuanced memory capture.
- **Vector Search**: Transition to `pgvector` for semantic similarity retrieval.
- **Multi-Platform**: Support for Claude.ai, Gemini, and local LLMs (Ollama).
- **Encrypted Sync**: End-to-end encryption for user memories.

---

## 📄 License
MIT License. Built with ❤️ for the future of agentic memory.
