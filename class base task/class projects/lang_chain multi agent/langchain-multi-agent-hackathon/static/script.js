
const chatForm = document.getElementById("chat-form");
const messageInput = document.getElementById("message-input");
const chatBox = document.getElementById("chat-box");
const loading = document.getElementById("loading");
const sendButton = document.getElementById("send-button");

let sessionId = sessionStorage.getItem("study_tutor_session");

if (!sessionId) {
    sessionId = crypto.randomUUID();
    sessionStorage.setItem("study_tutor_session", sessionId);
}


function addMessage(content, sender) {
    const message = document.createElement("div");

    message.classList.add("message", sender);
    message.textContent = content;

    chatBox.appendChild(message);
    chatBox.scrollTop = chatBox.scrollHeight;
}


chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const message = messageInput.value.trim();

    if (!message) return;

    addMessage(message, "user");
    messageInput.value = "";

    loading.hidden = false;
    sendButton.disabled = true;

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message,
                session_id: sessionId
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Request failed.");
        }

        sessionId = data.session_id;
        sessionStorage.setItem("study_tutor_session", sessionId);

        addMessage(data.response, "assistant");

        console.log("Selected Agent:", data.agent);

    } catch (error) {
        addMessage(
            "Sorry, something went wrong. Please try again.",
            "assistant"
        );

        console.error(error);

    } finally {
        loading.hidden = true;
        sendButton.disabled = false;
        messageInput.focus();
    }
});
