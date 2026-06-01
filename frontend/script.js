async function sendMessage() {

    const input = document.getElementById(
        "user-input"
    );

    const message = input.value;

    if (!message) return;


    const chatBox = document.getElementById(
        "chat-box"
    );


    // ------------------------------------
    // SHOW USER MESSAGE
    // ------------------------------------

    chatBox.innerHTML += `
        <div class="user-message">
            <b>You:</b> ${message}
        </div>
    `;


    input.value = "";


    // ------------------------------------
    // SEND TO FLASK BACKEND
    // ------------------------------------

    const response = await fetch(
        "http://127.0.0.1:5000/chat",
        {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })
        }
    );


    const data = await response.json();


    // ------------------------------------
    // SHOW BOT RESPONSE
    // ------------------------------------

    chatBox.innerHTML += `
        <div class="bot-message">
            <b>Bot:</b> ${data.response}
        </div>
    `;


    // ------------------------------------
    // AUTO SCROLL
    // ------------------------------------

    chatBox.scrollTop = chatBox.scrollHeight;
}