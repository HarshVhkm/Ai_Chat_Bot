function sendMessage() {
    let input = document.getElementById("user-input");
    let chatBox = document.getElementById("chat-box");

    let userMsg = `<p><b>You:</b> ${input.value}</p>`;
    chatBox.innerHTML += userMsg;

    fetch("http://127.0.0.1:5000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: input.value })
    })
    .then(res => res.json())
    .then(data => {
        let botMsg = `<p><b>Bot:</b> ${data.reply}</p>`;
        chatBox.innerHTML += botMsg;
        chatBox.scrollTop = chatBox.scrollHeight;
    });

    input.value = "";
}
    