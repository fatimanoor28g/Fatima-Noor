
const chatMessages = document.getElementById("chatMessages");
const messageInput = document.getElementById("messageInput");
const sendBtn = document.getElementById("sendBtn");
const newChatBtn = document.getElementById("newChatBtn");

const connectionStatus = document.getElementById("connectionStatus");
const statusDot = document.getElementById("statusDot");

let socket = null;
let isLoading = false;
let streamingContent = null;


// Get or create browser session ID
function getSessionId() {

    let sessionId = localStorage.getItem("studyTutorSession");

    if (!sessionId) {
        sessionId = crypto.randomUUID();
        localStorage.setItem("studyTutorSession", sessionId);
    }

    return sessionId;
}


let sessionId = getSessionId();


// Update connection status
function updateStatus(connected) {

    if (connected) {

        connectionStatus.textContent = "Connected";
        statusDot.classList.add("connected");

    } else {

        connectionStatus.textContent = "Disconnected";
        statusDot.classList.remove("connected");
    }
}


// Remove welcome screen
function removeWelcomeScreen() {

    const welcome = document.getElementById("welcomeScreen");

    if (welcome) {
        welcome.remove();
    }
}


// Display normal message
function addMessage(role, message) {

    removeWelcomeScreen();

    const messageDiv = document.createElement("div");
    messageDiv.className = `message ${role}`;

    const contentDiv = document.createElement("div");
    contentDiv.className = "message-content";

    contentDiv.textContent = message;

    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);

    chatMessages.scrollTop = chatMessages.scrollHeight;
}


// Create an empty assistant message for streaming
function createStreamingMessage() {

    removeWelcomeScreen();

    const messageDiv = document.createElement("div");
    messageDiv.className = "message assistant";

    const contentDiv = document.createElement("div");
    contentDiv.className = "message-content";

    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);

    chatMessages.scrollTop = chatMessages.scrollHeight;

    return contentDiv;
}


// Append incoming text chunks
function appendStreamingText(text) {

    if (!streamingContent) {
        streamingContent = createStreamingMessage();
    }

    streamingContent.textContent += text;

    chatMessages.scrollTop = chatMessages.scrollHeight;
}


// Loading indicator
function showLoading() {

    removeLoading();

    const loadingDiv = document.createElement("div");

    loadingDiv.id = "loadingIndicator";
    loadingDiv.className = "typing";
    loadingDiv.textContent = "StudyMate is thinking...";

    chatMessages.appendChild(loadingDiv);

    chatMessages.scrollTop = chatMessages.scrollHeight;
}


// Remove loading indicator
function removeLoading() {

    const loading = document.getElementById("loadingIndicator");

    if (loading) {
        loading.remove();
    }
}


// Enable or disable input
function setLoading(loading) {

    isLoading = loading;

    sendBtn.disabled = loading || !messageInput.value.trim();

    messageInput.disabled = loading;
}


// Connect WebSocket
function connectWebSocket() {

    const protocol =
        window.location.protocol === "https:" ? "wss:" : "ws:";

    const wsUrl =
        `${protocol}//${window.location.host}/ws/${sessionId}`;

    socket = new WebSocket(wsUrl);


    socket.onopen = function () {

        updateStatus(true);

    };


    socket.onmessage = function (event) {

        const data = JSON.parse(event.data);


        // Response streaming started
        if (data.type === "start") {

            removeLoading();

            streamingContent = createStreamingMessage();

        }


        // Receive and display each chunk
        else if (data.type === "chunk") {

            removeLoading();

            appendStreamingText(data.content);

        }


        // Streaming completed
        else if (data.type === "done") {

            removeLoading();

            streamingContent = null;

            setLoading(false);

        }


        // Error handling
        else if (data.type === "error") {

            removeLoading();

            streamingContent = null;

            addMessage("error", data.error);

            setLoading(false);

        }

    };


    socket.onerror = function () {

        removeLoading();

        streamingContent = null;

        setLoading(false);

        updateStatus(false);

        addMessage(
            "error",
            "Connection error. Please check your server."
        );

    };


    socket.onclose = function () {

        updateStatus(false);

        removeLoading();

        streamingContent = null;

        setLoading(false);

    };

}


// Send message
function sendMessage() {

    const message = messageInput.value.trim();

    if (!message || isLoading) {
        return;
    }

    if (!socket || socket.readyState !== WebSocket.OPEN) {

        addMessage(
            "error",
            "Tutor is not connected. Please refresh the page."
        );

        return;
    }


    addMessage("user", message);

    socket.send(message);

    messageInput.value = "";

    messageInput.style.height = "auto";

    setLoading(true);

    showLoading();

}


// Load previous conversation
async function loadHistory() {

    try {

        const response = await fetch(
            `/history?session_id=${encodeURIComponent(sessionId)}`
        );

        if (!response.ok) {
            throw new Error("Could not load chat history.");
        }

        const data = await response.json();

        if (data.messages.length > 0) {

            data.messages.forEach((message) => {

                addMessage(message.role, message.content);

            });

        }

    } catch (error) {

        console.error("History Error:", error);

        addMessage(
            "error",
            "Previous chat history could not be loaded."
        );

    }

}


// New Chat
async function newChat() {

    const confirmed = window.confirm(
        "Are you sure you want to clear this conversation?"
    );

    if (!confirmed) {
        return;
    }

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


        if (!response.ok) {
            throw new Error("Could not reset chat.");
        }


        sessionId = crypto.randomUUID();

        localStorage.setItem("studyTutorSession", sessionId);


        if (socket) {
            socket.close();
        }


        streamingContent = null;

        setLoading(false);


        chatMessages.innerHTML = `

            <div class="welcome-screen" id="welcomeScreen">

                <div class="welcome-icon">✦</div>

                <h1>What would you like to learn today?</h1>

                <p>
                    Ask questions, understand concepts
                    or practice with quizzes.
                </p>

                <div class="suggestions">

                    <button class="suggestion">
                        Explain Python Decorators
                    </button>

                    <button class="suggestion">
                        Teach me Python Loops
                    </button>

                    <button class="suggestion">
                        Give me a Machine Learning quiz
                    </button>

                </div>

            </div>

        `;


        connectWebSocket();

    } catch (error) {

        addMessage(
            "error",
            "Could not clear chat. Please try again."
        );

        console.error(error);

    }

}


// Send button
sendBtn.addEventListener("click", sendMessage);


// New chat button
newChatBtn.addEventListener("click", newChat);


// Enter sends message; Shift + Enter creates a new line
messageInput.addEventListener("keydown", function (event) {

    if (event.key === "Enter" && !event.shiftKey) {

        event.preventDefault();

        sendMessage();

    }

});


// Input changes
messageInput.addEventListener("input", function () {

    sendBtn.disabled =
        isLoading || !messageInput.value.trim();

    messageInput.style.height = "auto";

    messageInput.style.height =
        Math.min(messageInput.scrollHeight, 130) + "px";

});


// Suggestion buttons
chatMessages.addEventListener("click", function (event) {

    if (event.target.classList.contains("suggestion")) {

        messageInput.value = event.target.textContent.trim();

        sendBtn.disabled = false;

        sendMessage();

    }

});


// Initialize application
async function initializeApp() {

    await loadHistory();

    connectWebSocket();

}


initializeApp();
