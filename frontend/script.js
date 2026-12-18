
const API = "http://127.0.0.1:8000";

async function loadStats() {
    try {
        const response = await fetch(`${API}/moderation/stats`);
        const data = await response.json();

        document.getElementById("published-count").textContent = data.PUBLISHED;
        document.getElementById("held-count").textContent = data.HELD;
        document.getElementById("blocked-count").textContent = data.BLOCKED;
    } catch (error) {
        console.error("Stats error:", error);
    }
}

document.getElementById("create-thread").addEventListener("click", async () => {
    const title = document.getElementById("thread-title").value.trim();
    const author = document.getElementById("thread-author").value.trim();

    if (!title || !author) {
        alert("Please enter thread title and author.");
        return;
    }

    try {
        const response = await fetch(`${API}/threads/`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ title, author })
        });

        const data = await response.json();

        if (!response.ok) throw new Error(data.detail || "Thread creation failed");

        document.getElementById("comment-thread-id").value = data.id;
        alert("Thread created! ID: " + data.id);
    } catch (error) {
        alert(error.message);
    }
});

document.getElementById("post-comment").addEventListener("click", async () => {
    const threadId = document.getElementById("comment-thread-id").value.trim();
    const author = document.getElementById("comment-author").value.trim();
    const text = document.getElementById("comment-text").value.trim();

    if (!threadId || !author || !text) {
        alert("Please complete all comment fields.");
        return;
    }

    try {
        const response = await fetch(`${API}/threads/${threadId}/comments`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ author, text })
        });

        const data = await response.json();

        if (!response.ok) throw new Error(data.detail || "Comment submission failed");

        alert("Moderation result: " + data.status);
        document.getElementById("comment-text").value = "";

        loadStats();
        loadQueue();
    } catch (error) {
        alert(error.message);
    }
});

async function loadQueue() {
    const container = document.getElementById("moderation-queue");

    try {
        const response = await fetch(`${API}/moderation/queue`);
        const comments = await response.json();

        container.innerHTML = "";

        if (!comments.length) {
            container.textContent = "No comments awaiting moderation.";
            return;
        }

        comments.forEach(comment => {
            const item = document.createElement("div");
            item.className = "queue-item";

            const content = document.createElement("p");
            content.textContent = comment.sanitized_text;

            const author = document.createElement("p");
            author.textContent = "Author: " + comment.author;

            const score = document.createElement("p");
            score.textContent = "Maximum toxicity: " + comment.max_score;

            const approve = document.createElement("button");
            approve.textContent = "Approve";
            approve.addEventListener("click", () => decideComment(comment.id, "PUBLISHED"));

            const block = document.createElement("button");
            block.textContent = "Block";
            block.addEventListener("click", () => decideComment(comment.id, "BLOCKED"));

            item.append(author, content, score, approve, block);
            container.appendChild(item);
        });
    } catch (error) {
        container.textContent = "Could not load moderation queue.";
        console.error(error);
    }
}

async function decideComment(id, decision) {
    try {
        const response = await fetch(`${API}/moderation/${id}/decide`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                decision,
                reason: "Reviewed through GuardRail dashboard"
            })
        });

        const data = await response.json();

        if (!response.ok) throw new Error(data.detail || "Decision failed");

        alert("Decision saved: " + data.status);
        loadQueue();
        loadStats();
    } catch (error) {
        alert(error.message);
    }
}

loadStats();
loadQueue();
