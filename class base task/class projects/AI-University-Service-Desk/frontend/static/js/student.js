
const API_URL = window.location.origin;
const WS_URL = API_URL.replace(/^http/, "ws") + "/ws/chat";

const user = JSON.parse(localStorage.getItem("studentUser") || "null");

let socket = null;
let conversationId = null;
let currentBotMessage = null;


// DISPLAY MESSAGE

function addMessage(content, className) {
    const chatMessages = document.getElementById("chatMessages");

    if (!chatMessages) return null;

    const message = document.createElement("div");
    message.className = `message ${className}`;
    message.textContent = content;

    chatMessages.appendChild(message);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return message;
}


// LOAD STUDENT DASHBOARD

async function loadDashboard() {
    if (!user) return;

    try {
        const response = await fetch(
            `${API_URL}/students/${user.id}/dashboard`
        );

        if (!response.ok) return;

        const data = await response.json();

        document.getElementById("studentName").textContent =
            data.student_name || user.name;

        document.getElementById("welcomeName").textContent =
            data.student_name || user.name;

        document.getElementById("totalComplaints").textContent =
            data.total_complaints ?? 0;

        document.getElementById("totalBookings").textContent =
            data.total_bookings ?? 0;

        await loadConversations();

        connectWebSocket();

    } catch (error) {
        console.error("Dashboard error:", error);
    }
}


// CONNECT WEBSOCKET

function connectWebSocket() {
    if (!user || socket?.readyState === WebSocket.OPEN) return;

    socket = new WebSocket(WS_URL);

    socket.onopen = () => {
        document.getElementById("connectionStatus").textContent =
            "Connected";
    };

    socket.onmessage = (event) => {
        const data = JSON.parse(event.data);

        if (data.type === "conversation_created") {
            conversationId = data.conversation_id;
            loadConversations();
        }

        if (data.type === "agent_selected") {
            console.log("Selected agent:", data.agent);
        }

        if (data.type === "tool_started") {
            console.log("Tool started:", data.tool);
        }

        if (data.type === "tool_completed") {
            console.log("Tool completed:", data.tool);
        }

        if (data.type === "token") {
            if (!currentBotMessage) {
                currentBotMessage = addMessage("", "bot-message");
            }

            currentBotMessage.textContent += data.content;

            const chatMessages =
                document.getElementById("chatMessages");

            chatMessages.scrollTop = chatMessages.scrollHeight;
        }

        if (data.type === "completed") {
            conversationId = data.conversation_id;
            currentBotMessage = null;

            loadDashboard();
        }

        if (data.type === "error") {
            addMessage(data.message, "error-message");
            currentBotMessage = null;
        }
    };

    socket.onclose = () => {
        document.getElementById("connectionStatus").textContent =
            "Disconnected";
    };

    socket.onerror = (error) => {
        console.error("WebSocket error:", error);
    };
}


// LOAD CONVERSATION LIST

async function loadConversations() {
    if (!user) return;

    try {
        const response = await fetch(
            `${API_URL}/conversations/user/${user.id}`
        );

        if (!response.ok) return;

        const conversations = await response.json();

        const conversationList =
            document.getElementById("conversationList");

        if (!conversationList) return;

        conversationList.innerHTML = "";

        conversations.forEach((conversation) => {
            const id = conversation.conversation_id;

            if (!id) return;

            const button = document.createElement("button");

            button.textContent =
                conversation.title || "New Conversation";

            button.addEventListener("click", () => {
                loadConversationMessages(id);
            });

            conversationList.appendChild(button);
        });

    } catch (error) {
        console.error("Conversation list error:", error);
    }
}


// LOAD OLD CONVERSATION MESSAGES

async function loadConversationMessages(id) {
    if (!id) return;

    try {
        const response = await fetch(
            `${API_URL}/conversations/${id}/messages`
        );

        if (!response.ok) {
            console.error("Messages could not be loaded.");
            return;
        }

        const messages = await response.json();

        conversationId = id;

        const chatMessages =
            document.getElementById("chatMessages");

        chatMessages.innerHTML = "";

        messages.forEach((message) => {
            const className =
                message.sender === "user"
                    ? "user-message"
                    : "bot-message";

            addMessage(message.content, className);
        });

    } catch (error) {
        console.error("Load messages error:", error);
    }
}


// SEND CHAT MESSAGE

const chatForm = document.getElementById("chatForm");

if (chatForm) {
    chatForm.addEventListener("submit", (event) => {
        event.preventDefault();

        const messageInput =
            document.getElementById("messageInput");

        const message = messageInput.value.trim();

        if (!message) return;

        if (!socket || socket.readyState !== WebSocket.OPEN) {
            addMessage("Connection is not available.", "error-message");
            return;
        }

        addMessage(message, "user-message");

        currentBotMessage = null;

        socket.send(JSON.stringify({
            type: "chat_message",
            message: message,
            user_id: user.id,
            conversation_id: conversationId
        }));

        messageInput.value = "";
    });
}


// LOGOUT

const logoutBtn = document.getElementById("logoutBtn");

if (logoutBtn) {
    logoutBtn.addEventListener("click", () => {
        localStorage.removeItem("studentUser");

        if (socket) {
            socket.close();
        }

        window.location.href = "/";
    });
}


// LOGIN

const loginForm = document.getElementById("loginForm");

if (loginForm) {
    loginForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        const email = document.getElementById("email").value;
        const password = document.getElementById("password").value;

        try {
            const response = await fetch(`${API_URL}/auth/login`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ email, password })
            });

            const data = await response.json();

            if (!response.ok) {
                document.getElementById("loginMessage").textContent =
                    data.detail || "Login failed.";
                return;
            }

            localStorage.setItem("studentUser", JSON.stringify({
                id: data.user_id,
                name: data.name,
                email: data.email,
                role: data.role
            }));

            window.location.href = "/student";

        } catch (error) {
            document.getElementById("loginMessage").textContent =
                "Unable to connect to server.";
        }
    });
}


// REGISTER

const registerForm = document.getElementById("registerForm");

if (registerForm) {
    registerForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        const name = document.getElementById("name").value;
        const email = document.getElementById("registerEmail").value;
        const password =
            document.getElementById("registerPassword").value;

        try {
            const response = await fetch(`${API_URL}/auth/register`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ name, email, password })
            });

            const data = await response.json();

            document.getElementById("loginMessage").textContent =
                response.ok
                    ? "Registration successful. Please login."
                    : data.detail || "Registration failed.";

        } catch (error) {
            document.getElementById("loginMessage").textContent =
                "Unable to connect to server.";
        }
    });
}


// SHOW / HIDE REGISTER FORM

const showRegister = document.getElementById("showRegister");

if (showRegister) {
    showRegister.addEventListener("click", () => {
        document.getElementById("registerForm").style.display = "block";
        document.getElementById("loginForm").style.display = "none";
    });
}


// BACK TO LOGIN

const backToLogin = document.getElementById("backToLogin");

if (backToLogin) {
    backToLogin.addEventListener("click", () => {
        document.getElementById("registerForm").style.display = "none";
        document.getElementById("loginForm").style.display = "block";
    });
}


// INITIALIZE STUDENT PAGE

if (window.location.pathname === "/student") {
    if (!user) {
        window.location.href = "/";
    } else {
        loadDashboard();
    }
}
