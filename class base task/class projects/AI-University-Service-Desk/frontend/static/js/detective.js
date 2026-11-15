
const API_BASE = "";

const caseDetails = {
    "CASE-LAPTOP": "Missing Laptop",
    "CASE-FOLDER": "Missing Blue Folder",
    "CASE-TXN": "Unexplained Transaction"
};

let currentCaseId = "CASE-LAPTOP";
let currentChatId = null;
let socket = null;
let assistantBubble = null;
let shouldSetChatTitle = false;


// ELEMENTS
const caseList = document.getElementById("caseList");
const chatHistory = document.getElementById("chatHistory");
const chatMessages = document.getElementById("chatMessages");
const currentCaseTitle = document.getElementById("currentCaseTitle");
const currentCaseIdElement = document.getElementById("currentCaseId");
const connectionStatus = document.getElementById("connectionStatus");
const agentStatus = document.getElementById("agentStatus");

const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const sendBtn = document.getElementById("sendBtn");

const evidenceForm = document.getElementById("evidenceUploadForm");
const evidenceFile = document.getElementById("evidenceFile");
const uploadBtn = document.getElementById("uploadBtn");
const evidenceList = document.getElementById("evidenceList");


// API HELPER
async function apiRequest(url, options = {}) {
    const response = await fetch(API_BASE + url, options);

    if (!response.ok) {
        let message = "Something went wrong.";

        try {
            const error = await response.json();
            message = error.detail || message;
        } catch {
            // Keep default message.
        }

        throw new Error(message);
    }

    return response.json();
}


// CHAT MESSAGE UI
function addMessage(role, content) {
    const welcome = chatMessages.querySelector(".welcome-message");

    if (welcome) {
        welcome.remove();
    }

    const bubble = document.createElement("div");
    bubble.className = `chat-message ${role}`;

    const roleLabel = document.createElement("span");
    roleLabel.className = "message-role";
    roleLabel.textContent = role === "user" ? "YOU" : "CASEFILES AI";

    const messageText = document.createElement("div");
    messageText.textContent = content;

    bubble.appendChild(roleLabel);
    bubble.appendChild(messageText);

    chatMessages.appendChild(bubble);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return messageText;
}


function showWelcomeMessage() {
    chatMessages.innerHTML = `
        <div class="welcome-message">
            <div class="welcome-mark">C</div>
            <h2>Welcome to Casefiles.</h2>
            <p>
                Review available evidence, examine case details,
                and organize your investigation.
            </p>
        </div>
    `;
}


// GENERATE INVESTIGATION TITLE
function generateChatTitle(message) {
    const text = message.toLowerCase();

    if (
        text.includes("laptop") ||
        text.includes("computer")
    ) {
        return "Missing Laptop Investigation";
    }

    if (
        text.includes("folder") ||
        text.includes("file")
    ) {
        return "Missing Folder Investigation";
    }

    if (
        text.includes("transaction") ||
        text.includes("tx-209") ||
        text.includes("payment")
    ) {
        return "Transaction Investigation";
    }

    if (
        text.includes("witness") ||
        text.includes("person") ||
        text.includes("people")
    ) {
        return "Witness Investigation";
    }

    if (
        text.includes("timeline") ||
        text.includes("chronology") ||
        text.includes("sequence")
    ) {
        return "Case Timeline Investigation";
    }

    const stopWords = [
        "where", "was", "were", "the", "is", "are",
        "who", "what", "when", "why", "how", "did",
        "does", "do", "can", "could", "would", "should",
        "a", "an", "in", "on", "at", "to", "of",
        "and", "or", "my", "me", "please", "tell",
        "show", "find", "explain"
    ];

    const words = message
        .replace(/[^\w\s-]/g, "")
        .split(/\s+/)
        .filter(word => (
            word &&
            !stopWords.includes(word.toLowerCase())
        ))
        .slice(0, 4);

    if (!words.length) {
        return caseDetails[currentCaseId] + " Investigation";
    }

    const title = words
        .map(word =>
            word.charAt(0).toUpperCase() + word.slice(1)
        )
        .join(" ");

    return `${title} Investigation`.slice(0, 50);
}


// UPDATE CHAT TITLE FROM FIRST MESSAGE
async function updateChatTitle(message) {
    if (!currentChatId || !shouldSetChatTitle) {
        return;
    }

    const chatId = currentChatId;
    const title = generateChatTitle(message);

    try {
        await apiRequest(`/api/chats/${chatId}`, {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                title: title
            })
        });

        shouldSetChatTitle = false;

        if (currentChatId === chatId) {
            await loadChatHistory();
        }

    } catch (error) {
        console.error("Chat title update failed:", error);
    }
}


// WEBSOCKET CONNECTION
function connectWebSocket(chatId) {
    if (socket) {
        socket.close();
        socket = null;
    }

    assistantBubble = null;

    const protocol = window.location.protocol === "https:"
        ? "wss:"
        : "ws:";

    const wsUrl =
        `${protocol}//${window.location.host}/ws/chats/${chatId}`;

    socket = new WebSocket(wsUrl);

    connectionStatus.textContent = "Connecting...";

    socket.onopen = () => {
        connectionStatus.textContent = "Connected";
        agentStatus.textContent = "Ready for investigation";
    };

    socket.onmessage = (event) => {
        const data = JSON.parse(event.data);

        switch (data.event) {

            case "agent:selected":
                agentStatus.textContent =
                    `Agent selected: ${data.agent}`;
                break;

            case "tool:started":
                agentStatus.textContent =
                    `Working with tool: ${data.tool}`;
                break;

            case "tool:completed":
                agentStatus.textContent =
                    `Completed: ${data.tool}`;
                break;

            case "chat:token":
                if (!assistantBubble) {
                    assistantBubble = addMessage("assistant", "");
                }

                assistantBubble.textContent += data.token;

                chatMessages.scrollTop =
                    chatMessages.scrollHeight;
                break;

            case "chat:completed":
                if (!assistantBubble) {
                    addMessage("assistant", data.message);
                }

                assistantBubble = null;
                agentStatus.textContent = "Response completed";
                break;

            case "chat:error":
                agentStatus.textContent =
                    `Error: ${data.message}`;

                assistantBubble = null;
                break;
        }
    };

    socket.onerror = () => {
        connectionStatus.textContent = "Connection error";
    };

    socket.onclose = () => {
        connectionStatus.textContent = "Disconnected";
    };
}


// LOAD CHAT HISTORY IN SIDEBAR
async function loadChatHistory() {
    try {
        const chats = await apiRequest("/api/chats/");

        const caseChats = chats.filter(
            chat => chat.case_id === currentCaseId
        );

        chatHistory.innerHTML = "";

        if (!caseChats.length) {
            chatHistory.innerHTML =
                '<p class="empty-history">No investigations yet.</p>';
            return;
        }

        caseChats.forEach(chat => {
            const button = document.createElement("button");

            button.className = "case-item";
            button.style.width = "100%";

            const title = document.createElement("strong");
            title.textContent = chat.title || "New Investigation";

            button.appendChild(title);

            if (chat.chat_id === currentChatId) {
                button.classList.add("active");
            }

            button.addEventListener("click", () => {
                openChat(chat.chat_id);
            });

            chatHistory.appendChild(button);
        });

    } catch (error) {
        chatHistory.textContent = error.message;
    }
}


// LOAD CHAT MESSAGES
async function loadMessages(chatId) {
    chatMessages.innerHTML = "";

    try {
        const messages = await apiRequest(
            `/api/chats/${chatId}/messages`
        );

        if (!messages.length) {
            showWelcomeMessage();
            return [];
        }

        messages.forEach(message => {
            addMessage(message.role, message.content);
        });

        return messages;

    } catch (error) {
        showWelcomeMessage();
        agentStatus.textContent = error.message;
        return [];
    }
}


// OPEN EXISTING CHAT
async function openChat(chatId) {
    currentChatId = chatId;
    shouldSetChatTitle = false;

    try {
        const chats = await apiRequest("/api/chats/");

        const selectedChat = chats.find(
            chat => chat.chat_id === chatId
        );

        const messages = await loadMessages(chatId);

        if (
            selectedChat &&
            selectedChat.title === "New Investigation" &&
            messages.length === 0
        ) {
            shouldSetChatTitle = true;
        }

    } catch (error) {
        agentStatus.textContent = error.message;
    }

    connectWebSocket(chatId);
    await loadChatHistory();
}


// CREATE NEW CHAT
async function createNewChat() {
    try {
        const chat = await apiRequest("/api/chats/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                case_id: currentCaseId,
                title: "New Investigation"
            })
        });

        await openChat(chat.chat_id);

    } catch (error) {
        agentStatus.textContent = error.message;
    }
}


// LOAD OR CREATE CHAT FOR SELECTED CASE
async function loadCaseChat() {
    try {
        const chats = await apiRequest("/api/chats/");

        const caseChats = chats.filter(
            chat => chat.case_id === currentCaseId
        );

        if (caseChats.length) {
            await openChat(caseChats[0].chat_id);
        } else {
            await createNewChat();
        }

    } catch (error) {
        agentStatus.textContent = error.message;
    }
}


// CASE SELECTION
caseList.addEventListener("click", async (event) => {
    const button = event.target.closest("[data-case]");

    if (!button) return;

    currentCaseId = button.dataset.case;

    document.querySelectorAll(".case-item[data-case]")
        .forEach(item => item.classList.remove("active"));

    button.classList.add("active");

    currentCaseTitle.textContent =
        caseDetails[currentCaseId];

    currentCaseIdElement.textContent = currentCaseId;

    await loadCaseChat();
    await loadEvidence();
});


// NEW INVESTIGATION BUTTON
document.getElementById("newChatBtn")
    .addEventListener("click", createNewChat);


// SEND CHAT MESSAGE
chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const message = messageInput.value.trim();

    if (!message) return;

    if (!socket || socket.readyState !== WebSocket.OPEN) {
        agentStatus.textContent =
            "WebSocket is not connected. Please wait.";
        return;
    }

    addMessage("user", message);

    assistantBubble = null;

    socket.send(JSON.stringify({
        event: "chat:send",
        message: message
    }));

    messageInput.value = "";
    agentStatus.textContent = "Processing your message...";

    // Update title only for the first message.
    await updateChatTitle(message);
});


// EVIDENCE LIST
async function loadEvidence() {
    evidenceList.innerHTML =
        '<p class="empty-evidence">Loading evidence...</p>';

    try {
        const data = await apiRequest(
            `/api/cases/${currentCaseId}/evidence`
        );

        evidenceList.innerHTML = "";

        if (!data.evidence.length) {
            evidenceList.innerHTML =
                '<p class="empty-evidence">No evidence found.</p>';
            return;
        }

        data.evidence.forEach(filename => {
            const item = document.createElement("div");
            item.className = "evidence-item";
            item.textContent = `▤  ${filename}`;

            evidenceList.appendChild(item);
        });

    } catch (error) {
        evidenceList.textContent = error.message;
    }
}


// UPLOAD TXT EVIDENCE
evidenceForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const file = evidenceFile.files[0];

    if (!file) {
        alert("Please select a TXT file.");
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    uploadBtn.disabled = true;
    uploadBtn.textContent = "Uploading...";

    try {
        const result = await apiRequest(
            `/api/cases/${currentCaseId}/evidence`,
            {
                method: "POST",
                body: formData
            }
        );

        alert(result.message);

        evidenceForm.reset();
        await loadEvidence();

    } catch (error) {
        alert(error.message);

    } finally {
        uploadBtn.disabled = false;
        uploadBtn.textContent = "Upload Document";
    }
});


// INITIALIZE WORKSPACE
async function initializeWorkspace() {
    await loadCaseChat();
    await loadEvidence();
}

initializeWorkspace();
