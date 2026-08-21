// PawBuddy AI Floating Chatbox Handler
document.addEventListener('DOMContentLoaded', () => {
    const bubbleBtn = document.getElementById('pawbuddy-bubble');
    const chatWindow = document.getElementById('pawbuddy-chat');
    const closeBtn = document.getElementById('close-pawbuddy-chat');
    const chatForm = document.getElementById('pawbuddy-form');
    const chatInput = document.getElementById('pawbuddy-input');
    const messagesContainer = document.getElementById('pawbuddy-messages');

    if (!bubbleBtn || !chatWindow) return;

    // Toggle Chat Window
    bubbleBtn.addEventListener('click', () => {
        if (chatWindow.style.display === 'flex') {
            chatWindow.style.display = 'none';
        } else {
            chatWindow.style.display = 'flex';
            if (chatInput) chatInput.focus();
        }
    });

    if (closeBtn) {
        closeBtn.addEventListener('click', () => {
            chatWindow.style.display = 'none';
        });
    }

    // Quick Prompt Chips
    document.addEventListener('click', (e) => {
        if (e.target.classList.contains('btn-prompt-chip')) {
            const promptText = e.target.getAttribute('data-prompt');
            if (promptText) {
                sendMessage(promptText);
            }
        }
    });

    // Handle Form Submit
    if (chatForm) {
        chatForm.addEventListener('submit', (e) => {
            e.preventDefault();
            const msg = chatInput.value.trim();
            if (!msg) return;
            chatInput.value = '';
            sendMessage(msg);
        });
    }

    function appendMessage(text, isUser = false) {
        const bubble = document.createElement('div');
        bubble.className = `chat-bubble ${isUser ? 'chat-bubble-user' : 'chat-bubble-ai'}`;
        
        if (!isUser) {
            // Format basic markdown bold and newlines
            let formatted = text
                .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
                .replace(/### (.*?)\n/g, '<h6 class="fw-bold text-teal mt-1 mb-1">$1</h6>')
                .replace(/- (.*?)\n/g, '• $1<br>')
                .replace(/\n/g, '<br>');
            bubble.innerHTML = `<div class="fw-bold small text-teal mb-1"><i class="fas fa-paw me-1"></i> PawBuddy</div>` + formatted;
        } else {
            bubble.textContent = text;
        }

        messagesContainer.appendChild(bubble);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    function sendMessage(text) {
        appendMessage(text, true);

        // Show typing indicator
        const typingIndicator = document.createElement('div');
        typingIndicator.className = 'chat-bubble chat-bubble-ai text-muted small fst-italic';
        typingIndicator.id = 'typing-indicator';
        typingIndicator.innerHTML = '<i class="fas fa-paw fa-spin me-1 text-teal"></i> PawBuddy is thinking...';
        messagesContainer.appendChild(typingIndicator);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;

        fetch('/api/pawbuddy/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: text })
        })
        .then(res => res.json())
        .then(data => {
            const ind = document.getElementById('typing-indicator');
            if (ind) ind.remove();
            appendMessage(data.reply || "PawConnect is happy to assist you! Feel free to ask more.");
        })
        .catch(err => {
            const ind = document.getElementById('typing-indicator');
            if (ind) ind.remove();
            appendMessage("PawBuddy is currently resting. Please feel free to explore our pets in the Adopt tab!");
        });
    }
});
