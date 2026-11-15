
const chatMessages = document.getElementById("chatMessages");
const messageInput = document.getElementById("messageInput");
const sendBtn = document.getElementById("sendBtn");
const newChatBtn = document.getElementById("newChatBtn");

const connectionStatus = document.getElementById("connectionStatus");
const statusDot = document.getElementById("statusDot");

const fileInput = document.getElementById("fileInput");
const uploadStatus = document.getElementById("uploadStatus");
const documentList = document.getElementById("documentList");

let socket = null;
let isLoading = false;
let currentAIMessage = null;
let reconnectTimer = null;

let sessionId = localStorage.getItem("novatech_session_id");

if (!sessionId) {
    sessionId = crypto.randomUUID();
    localStorage.setItem("novatech_session_id", sessionId);
}


// ==========================================
// WEBSOCKET CONNECTION
// ==========================================

function connectWebSocket() {

    const protocol =
        location.protocol === "https:" ? "wss:" : "ws:";

    socket = new WebSocket(
        `${protocol}//${location.host}/ws/chat/${sessionId}`
    );

    socket.onopen = () => {

        connectionStatus.textContent = "Connected";
        statusDot.className = "status-dot connected";

        if (reconnectTimer) {
            clearTimeout(reconnectTimer);
            reconnectTimer = null;
        }
    };


    socket.onclose = () => {

        connectionStatus.textContent = "Disconnected";
        statusDot.className = "status-dot disconnected";

        if (!isLoading) {
            reconnectTimer = setTimeout(() => {
                connectWebSocket();
            }, 2000);
        }
    };


    socket.onerror = () => {

        connectionStatus.textContent = "Connection error";
        statusDot.className = "status-dot disconnected";
    };


    socket.onmessage = (event) => {

        let data;

        try {
            data = JSON.parse(event.data);
        } catch (error) {
            console.error("Invalid WebSocket message:", error);
            return;
        }


        // Processing status
        if (data.type === "status") {

            currentAIMessage = createMessage("ai-message");

            currentAIMessage.textContent = data.message;
        }


        // Receive streaming tokens
        else if (data.type === "token") {

            if (!currentAIMessage) {

                currentAIMessage = createMessage("ai-message");
            }

            if (
                currentAIMessage.textContent ===
                "Processing your question..."
            ) {

                currentAIMessage.textContent = "";
            }

            // Append each incoming token
            currentAIMessage.textContent += data.content;

            scrollToBottom();
        }


        // Response completed
        else if (data.type === "done") {

            currentAIMessage = null;

            isLoading = false;

            sendBtn.disabled = false;
            messageInput.disabled = false;

            messageInput.focus();
        }


        // Error received
        else if (data.type === "error") {

            if (!currentAIMessage) {

                currentAIMessage = createMessage("ai-message");
            }

            currentAIMessage.textContent =
                "Error: " + data.message;

            currentAIMessage = null;

            isLoading = false;

            sendBtn.disabled = false;
            messageInput.disabled = false;
        }
    };
}


// ==========================================
// CREATE CHAT MESSAGE
// ==========================================

function createMessage(className) {

    const message = document.createElement("div");

    message.className = `message ${className}`;

    chatMessages.appendChild(message);

    scrollToBottom();

    return message;
}


// ==========================================
// SCROLL TO BOTTOM
// ==========================================

function scrollToBottom() {

    chatMessages.scrollTop = chatMessages.scrollHeight;
}


// ==========================================
// SEND CHAT MESSAGE
// ==========================================

function sendMessage() {

    const message = messageInput.value.trim();

    if (!message || isLoading) {
        return;
    }

    if (!socket || socket.readyState !== WebSocket.OPEN) {

        alert("WebSocket is not connected. Please wait.");

        return;
    }

    const welcome =
        document.querySelector(".welcome-message");

    if (welcome) {
        welcome.remove();
    }

    createMessage("user-message").textContent = message;

    isLoading = true;

    sendBtn.disabled = true;
    messageInput.disabled = true;

    messageInput.value = "";

    socket.send(message);
}


// ==========================================
// SEND BUTTON
// ==========================================

sendBtn.addEventListener("click", sendMessage);


// ==========================================
// ENTER KEY
// ==========================================

messageInput.addEventListener("keydown", (event) => {

    if (event.key === "Enter" && !event.shiftKey) {

        event.preventDefault();

        sendMessage();
    }
});


// ==========================================
// NEW CONVERSATION
// ==========================================

newChatBtn.addEventListener("click", () => {

    sessionId = crypto.randomUUID();

    localStorage.setItem(
        "novatech_session_id",
        sessionId
    );

    if (reconnectTimer) {
        clearTimeout(reconnectTimer);
        reconnectTimer = null;
    }

    if (socket) {
        socket.close();
    }

    isLoading = false;
    currentAIMessage = null;

    sendBtn.disabled = false;
    messageInput.disabled = false;

    chatMessages.innerHTML = `
        <div class="welcome-message">
            <div class="welcome-icon">N</div>
            <h2>Welcome to NovaTech Support</h2>
            <p>How can I help you today?</p>
        </div>
    `;

    connectWebSocket();
});


// ==========================================
// UPLOAD TXT DOCUMENT
// ==========================================

fileInput.addEventListener("change", async () => {

    const file = fileInput.files[0];

    if (!file) {
        return;
    }

    const formData = new FormData();

    formData.append("file", file);

    uploadStatus.textContent = "Uploading document...";

    try {

        const response = await fetch(
            "/api/documents/upload",
            {
                method: "POST",
                body: formData
            }
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                result.detail || "Document upload failed."
            );
        }

        uploadStatus.textContent =
            `${result.filename} uploaded successfully!`;

        await loadDocuments();

    } catch (error) {

        uploadStatus.textContent = error.message;

    } finally {

        fileInput.value = "";
    }
});


// ==========================================
// LOAD DOCUMENTS
// ==========================================

async function loadDocuments() {

    try {

        const response = await fetch("/api/documents");

        if (!response.ok) {
            throw new Error("Could not load documents.");
        }

        const result = await response.json();

        documentList.innerHTML = "";

        if (
            !result.documents ||
            result.documents.length === 0
        ) {

            documentList.textContent =
                "No documents uploaded.";

            return;
        }

        result.documents.forEach((doc) => {

            const item = document.createElement("div");

            item.className = "document-item";

            item.textContent =
                `${doc.filename} (${doc.chunks_count} chunks)`;

            documentList.appendChild(item);
        });

    } catch (error) {

        documentList.textContent =
            "Documents unavailable.";

        console.error(error);
    }
}


// ==========================================
// START APPLICATION
// ==========================================

connectWebSocket();

loadDocuments();
