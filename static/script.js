function send() {
  let message = document.getElementById("msg").value;
  if (!message.trim()) return;


  const chatMessages = document.getElementById("chatMessages");
  chatMessages.innerHTML += `
                <div class="message user-message">
                    <div class="bubble">${message}</div>
                </div>
            `;


  document.getElementById("msg").value = "";


  document.getElementById("typingIndicator").style.display = "block";

  chatMessages.scrollTop = chatMessages.scrollHeight;

  fetch("/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message }),
  })
    .then((res) => res.json())
    .then((data) => {

      document.getElementById("typingIndicator").style.display = "none";

      chatMessages.innerHTML += `
                    <div class="message bot-message">
                        <div class="bubble">${data.reply}</div>
                    </div>
                `;


      chatMessages.scrollTop = chatMessages.scrollHeight;
    })
    .catch((error) => {
      document.getElementById("typingIndicator").style.display = "none";
      chatMessages.innerHTML += `
                    <div class="message bot-message">
                        <div class="bubble">Sorry, something went wrong. Please try again.</div>
                    </div>
                `;
    });
}
