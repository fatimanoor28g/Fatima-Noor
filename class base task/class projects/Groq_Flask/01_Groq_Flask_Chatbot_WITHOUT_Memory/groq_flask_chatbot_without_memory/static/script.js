
const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const chatMessages = document.getElementById("chatMessages");
const sendButton = document.getElementById("sendButton");
const clearButton = document.getElementById("clearButton");
const statusText = document.getElementById("statusText");

// Add a message to the chat screen
function addMessage(role, content) {
    const article = document.createElement("article");

    article.className =
        role === "user"
            ? "message user-message"
            : "message assistant-message";

    const label = document.createElement("div");
    label.className = "message-label";
    label.textContent = role === "user" ? "You" : "Assistant";

    const bubble = document.createElement("div");
    bubble.className = "message-bubble";
    bubble.textContent = content;

    article.appendChild(label);
    article.appendChild(bubble);
    chatMessages.appendChild(article);

    chatMessages.scrollTop = chatMessages.scrollHeight;

    return article;
}

// Send message to FastAPI backend
chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const message = messageInput.value.trim();

    if (!message || sendButton.disabled) {
        return;
    }

    // Display user's message before calling the API
    addMessage("user", message);

    messageInput.value = "";
    sendButton.disabled = true;
    statusText.textContent = "Connecting to FastAPI...";

    const thinkingMessage = addMessage("assistant", "Thinking...");

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || data.error || `Request failed (${response.status})`
            );
        }

        if (typeof data.reply !== "string") {
            throw new Error("The backend did not return a valid reply.");
        }

        // Replace the temporary message with the AI response
        thinkingMessage.querySelector(".message-bubble").textContent =
            data.reply;

        statusText.textContent = `Model: ${data.model || "Groq"}`;

    } catch (error) {
        thinkingMessage.querySelector(".message-bubble").textContent =
            `Error: ${error.message}`;

        statusText.textContent = "Request failed. Check the terminal.";
        console.error("Chat request failed:", error);

    } finally {
        sendButton.disabled = false;
        messageInput.focus();
    }
});

// Press Enter to send; Shift + Enter creates a new line
messageInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        chatForm.requestSubmit();
    }
});

// Clear the visible chat only
clearButton.addEventListener("click", () => {
    chatMessages.replaceChildren();

    addMessage("assistant", "Screen cleared. Ask a new question.");

    statusText.textContent = "Ready";
    messageInput.focus();
});
