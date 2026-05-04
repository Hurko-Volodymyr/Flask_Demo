const chat = document.getElementById("chat");
const form = document.getElementById("chat-form");
const input = document.getElementById("message-input");
const sendAgainBtn = document.getElementById("send-again");

let lastMessage = "";

function addMessage(text, role, meta = "") {
  const item = document.createElement("div");
  item.className = `msg ${role}`;
  item.innerHTML = `<strong>${role === "user" ? "Ти" : "Бот"}:</strong> ${text}
    ${meta ? `<div class="meta">${meta}</div>` : ""}`;
  chat.appendChild(item);
  chat.scrollTop = chat.scrollHeight;
}

async function sendMessage(message) {
  addMessage(message, "user");

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });

    const data = await response.json();
    if (!response.ok) {
      addMessage(data.error || "Помилка запиту", "bot");
      return;
    }

    const meta = `cached: ${data.cached ? "yes" : "no"} | time: ${data.processing_seconds}s`;
    addMessage(data.reply, "bot", meta);
  } catch (error) {
    addMessage(`Мережева помилка: ${error.message}`, "bot");
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const message = input.value.trim();
  if (!message) return;

  lastMessage = message;
  input.value = "";
  await sendMessage(message);
});

sendAgainBtn.addEventListener("click", async () => {
  if (!lastMessage) {
    addMessage("Спочатку надішли хоч одне повідомлення.", "bot");
    return;
  }
  await sendMessage(lastMessage);
});
