
const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const chatMessages = document.getElementById("chatMessages");
const sendButton = document.getElementById("sendButton");
const clearButton = document.getElementById("clearButton");
const statusText = document.getElementById("statusText");


// 1. CREATE ONE chat_id

function createChatId() {
    if (window.crypto && crypto.randomUUID) {
        return crypto.randomUUID();
    }

    return (
        "chat-" +
        Date.now() +
        "-" +
        Math.random().toString(16).slice(2)
    );
}

let chatId = createChatId();


// 2. ADD MESSAGE TO PAGE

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
}


// 3. SEND MESSAGE WITH chat_id

chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const message = messageInput.value.trim();

    if (!message) {
        return;
    }

    addMessage("user", message);

    messageInput.value = "";
    sendButton.disabled = true;
    statusText.textContent = "Thinking...";

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                chat_id: chatId,
                message: message
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail ||
                data.error ||
                "Something went wrong."
            );
        }

        addMessage("assistant", data.reply);

        statusText.textContent =
            `Memory messages: ${data.memory_messages}`;

    } catch (error) {
        addMessage("assistant", `Error: ${error.message}`);
        statusText.textContent = "Request failed.";

    } finally {
        sendButton.disabled = false;
        messageInput.focus();
    }
});


// 4. ENTER TO SEND

messageInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        chatForm.requestSubmit();
    }
});


// 5. CLEAR CONVERSATION MEMORY

clearButton.addEventListener("click", async () => {
    try {
        const response = await fetch("/clear-memory", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                chat_id: chatId
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail ||
                data.error ||
                "Could not clear memory."
            );
        }

        chatMessages.innerHTML = "";

        addMessage(
            "assistant",
            "Memory cleared. Start a new conversation."
        );

        statusText.textContent = "Memory messages: 0";
        messageInput.focus();

    } catch (error) {
        statusText.textContent = `Error: ${error.message}`;
    }
});
