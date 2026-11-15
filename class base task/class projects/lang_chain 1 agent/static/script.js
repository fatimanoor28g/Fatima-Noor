
const chatBox = document.getElementById("chatBox");
const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const sendBtn = document.getElementById("sendBtn");
const resetBtn = document.getElementById("resetBtn");
const statusBox = document.getElementById("status");

// Create and preserve unique session ID
let sessionId = localStorage.getItem("study_session_id");

if (!sessionId) {
    sessionId = crypto.randomUUID();
    localStorage.setItem("study_session_id", sessionId);
}


// Display messages safely
function addMessage(role, content) {

    const message = document.createElement("div");

    message.className = `message ${role}`;

    message.textContent = content;

    chatBox.appendChild(message);

    chatBox.scrollTop = chatBox.scrollHeight;
}


// Load previous chat history
async function loadHistory() {

    try {

        const response = await fetch(
            `/history?session_id=${encodeURIComponent(sessionId)}`
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Could not load history.");
        }

        chatBox.innerHTML = "";

        if (data.messages.length === 0) {

            addMessage(
                "assistant",
                "Hello! Welcome to AI Study Tutor. What would you like to learn?"
            );

            return;
        }

        data.messages.forEach(message => {

            const role = message.role === "user"
                ? "user"
                : "assistant";

            addMessage(role, message.content);

        });

    } catch (error) {

        statusBox.textContent = error.message;

    }
}


// Send message to Flask
chatForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const message = messageInput.value.trim();

    if (!message) return;

    addMessage("user", message);

    messageInput.value = "";

    sendBtn.disabled = true;

    statusBox.textContent = "AI Tutor is thinking...";

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                session_id: sessionId,
                message: message
            })

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Request failed.");
        }

        addMessage("assistant", data.reply);

        statusBox.textContent = "";

    } catch (error) {

        addMessage(
            "assistant",
            "Error: " + error.message
        );

        statusBox.textContent = "Please try again.";

    } finally {

        sendBtn.disabled = false;

        messageInput.focus();

    }

});


// Reset current session only
resetBtn.addEventListener("click", async function() {

    if (!confirm("Clear this chat history?")) return;

    resetBtn.disabled = true;

    try {

        const response = await fetch("/reset", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                session_id: sessionId
            })

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Reset failed.");
        }

        chatBox.innerHTML = "";

        addMessage(
            "assistant",
            "New conversation started. How can I help?"
        );

        statusBox.textContent = "";

    } catch (error) {

        statusBox.textContent = error.message;

    } finally {

        resetBtn.disabled = false;

    }

});


// Restore conversation when page opens or refreshes
loadHistory();
