<<<<<<< Updated upstream
function showMessage(text, type) {}
=======
let messageTimer;

function showMessage(text, type = "info") {
  const box = document.getElementById("message");
  box.textContent = text;
  box.className = type;
  box.hidden = false;
  clearTimeout(messageTimer);
  messageTimer = setTimeout(() => (box.hidden = true), 4000);
}
>>>>>>> Stashed changes
