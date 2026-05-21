async function sendMessage() {
    const inputField = document.getElementById("user-input");
    const message = inputField.value;
    const chatBox = document.getElementById("chat-box");

    if (!message) return;

    chatBox.innerHTML += `<div class="message user">${message}</div>`;
    inputField.value = "";

    const response = await fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message })
    });

    const data = await response.json();

    chatBox.innerHTML += `<div class="message bot">${data.response}</div>`;
    chatBox.scrollTop = chatBox.scrollHeight;
}
