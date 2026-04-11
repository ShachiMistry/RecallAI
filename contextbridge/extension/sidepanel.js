const API_BASE = "http://localhost:8000";
const USER_ID = 1;

document.addEventListener("DOMContentLoaded", () => {
    fetchMemories();

    document.getElementById("refresh-btn").addEventListener("click", () => {
        fetchMemories();
    });
});

async function fetchMemories() {
    const list = document.getElementById("memory-list");
    list.innerHTML = '<div class="loading">Fetching context...</div>';

    try {
        const response = await fetch(`${API_BASE}/memories/user/${USER_ID}`);
        const memories = await response.json();
        
        renderMemories(memories);
        updateStats(memories.length);
    } catch (err) {
        console.error("Failed to fetch memories:", err);
        list.innerHTML = '<div class="loading" style="color: #ef4444">Failed to connect to backend.</div>';
    }
}

function renderMemories(memories) {
    const list = document.getElementById("memory-list");
    list.innerHTML = "";

    if (memories.length === 0) {
        list.innerHTML = '<div class="loading">No memories captured yet. Start chatting to build context!</div>';
        return;
    }

    // Sort: Pinned first, then newest
    memories.sort((a, b) => {
        if (a.is_pinned && !b.is_pinned) return -1;
        if (!a.is_pinned && b.is_pinned) return 1;
        return new Date(b.created_at) - new Date(a.created_at);
    });

    memories.forEach(memory => {
        const card = document.createElement("div");
        card.className = "memory-card";
        
        card.innerHTML = `
            <div class="memory-header">
                <span class="type-tag">${memory.memory_type || 'Memory'}</span>
                <div class="score" style="font-size: 10px; color: var(--text-secondary)">Imp: ${memory.importance_score.toFixed(1)}</div>
            </div>
            <div class="memory-content">${memory.content}</div>
            <div class="memory-actions">
                <button class="action-btn btn-pin ${memory.is_pinned ? 'active' : ''}" data-id="${memory.id}">
                    ${memory.is_pinned ? 'Pinned' : 'Pin'}
                </button>
                <button class="action-btn btn-delete" data-id="${memory.id}">Delete</button>
            </div>
        `;

        // Event Listeners
        card.querySelector(".btn-pin").addEventListener("click", (e) => togglePin(memory.id, !memory.is_pinned));
        card.querySelector(".btn-delete").addEventListener("click", (e) => deleteMemory(memory.id));

        list.appendChild(card);
    });
}

async function togglePin(id, isPinned) {
    try {
        const response = await fetch(`${API_BASE}/memories/${id}/pin?is_pinned=${isPinned}`, {
            method: "PATCH"
        });
        if (response.ok) fetchMemories();
    } catch (err) {
        console.error("Failed to pin memory:", err);
    }
}

async function deleteMemory(id) {
    if (!confirm("Are you sure you want to delete this memory?")) return;

    try {
        const response = await fetch(`${API_BASE}/memories/${id}`, {
            method: "DELETE"
        });
        if (response.ok) fetchMemories();
    } catch (err) {
        console.error("Failed to delete memory:", err);
    }
}

function updateStats(count) {
    document.getElementById("memory-count").innerText = count;
}
