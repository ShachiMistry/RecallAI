const BACKEND_URL = "http://localhost:8000";
const USER_ID = 1; // Default for MVP

console.log("ContextBridge: Extension loaded.");

/**
 * Extracts messages from the ChatGPT DOM and syncs them to the backend.
 */
function captureMessages() {
  // Find all conversation turns
  const turns = document.querySelectorAll('div[data-testid^="conversation-turn-"]');

  turns.forEach((turn) => {
    // Deduplication: Only process if not already handled
    if (turn.getAttribute("data-cb-processed")) return;

    // Identify Role
    const isUser = turn.querySelector('div[data-testid="author-name-user"]');
    const role = isUser ? "user" : "assistant";

    // Extract Content
    // content-wrapper is a common class for the text block in ChatGPT
    const contentElement = turn.querySelector('.markdown, .whitespace-pre-wrap');
    if (!contentElement) return;

    const content = contentElement.innerText.trim();
    if (!content) return;

    // Get Session ID from URL
    const pathname = window.location.pathname;
    const sessionMatch = pathname.match(/\/c\/([a-z0-9-]+)/i);
    const sessionId = sessionMatch ? sessionMatch[1] : "default-session";

    const messageData = {
      session_id: sessionId,
      role: role,
      content: content
    };

    // Mark as processed BEFORE sending to avoid race conditions with observer
    turn.setAttribute("data-cb-processed", "true");

    syncToBackend(messageData);
  });
}

/**
 * Sends a message to the FastAPI backend.
 */
async function syncToBackend(data) {
  try {
    // 1. Ensure the session exists (Fire and forget creation for MVP)
    await fetch(`${BACKEND_URL}/sessions/`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ 
        id: data.session_id, 
        user_id: USER_ID,
        title: "Synced Conversation" 
      })
    });

    // 2. Sync the message
    const response = await fetch(`${BACKEND_URL}/messages/`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data)
    });

    if (response.ok) {
      console.log(`ContextBridge: Synced ${data.role} message from session ${data.session_id}`);
    } else {
      console.error("ContextBridge: Sync failed", await response.text());
    }
  } catch (err) {
    console.error("ContextBridge: Network error", err);
  }
}

// Observe changes to the body to catch new messages in real-time
const observer = new MutationObserver((mutations) => {
  captureMessages();
});

observer.observe(document.body, { childList: true, subtree: true });

// Initial capture for already loaded messages
captureMessages();
