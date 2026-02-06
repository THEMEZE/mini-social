function fetchMessages() {
    fetch("/messages")
        .then(res => res.json())
        .then(data => {
            const messagesDiv = document.getElementById("messages");
            messagesDiv.innerHTML = "";

            data.forEach(msg => {
                const p = document.createElement("p");
                p.innerHTML = `<strong>${msg[0]}</strong> [${msg[2]}] : ${msg[1]}`;
                messagesDiv.appendChild(p);
            });

            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        });
}

function sendMessage() {
    const input = document.getElementById("messageInput");
    const content = input.value;

    if (content.trim() === "") return;

    fetch("/send", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            username: USERNAME,
            content: content
        })
    });

    input.value = "";
}

setInterval(fetchMessages, 1000);
fetchMessages();
