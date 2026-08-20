// PawBuddy AI Assistant Client Controller

document.addEventListener('DOMContentLoaded', () => {
    const bubbleBtn = document.getElementById('pawbuddy-bubble');
    const chatWindow = document.getElementById('pawbuddy-chat');
    const closeBtn = document.getElementById('pawbuddy-close');
    const chatBody = document.getElementById('pawbuddy-body');
    const chatInput = document.getElementById('pawbuddy-input');
    const sendBtn = document.getElementById('pawbuddy-send');
    const quickPrompts = document.querySelectorAll('.quick-prompt-btn');

    if (bubbleBtn && chatWindow) {
        bubbleBtn.addEventListener('click', () => {
            chatWindow.classList.toggle('open');
            if (chatWindow.classList.contains('open')) {
                chatInput.focus();
                scrollToBottom();
            }
        });

        if (closeBtn) {
            closeBtn.addEventListener('click', () => {
                chatWindow.classList.remove('open');
            });
        }
    }

    function scrollToBottom() {
        if (chatBody) {
            chatBody.scrollTop = chatBody.scrollHeight;
        }
    }

    function renderMarkdown(text) {
        if (!text) return '';
        // Basic markdown formatting converter
        let html = text
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/\*(.*?)\*/g, '<em>$1</em>')
            .replace(/\[(.*?)\]\((.*?)\)/g, '<a href="$2" class="text-primary fw-bold text-decoration-underline">$1</a>')
            .replace(/\n/g, '<br>');
        return html;
    }

    async function sendPawBuddyMessage(message) {
        if (!message || !message.trim()) return;

        // Append user message
        const userDiv = document.createElement('div');
        userDiv.className = 'chat-msg user';
        userDiv.textContent = message;
        chatBody.appendChild(userDiv);
        chatInput.value = '';
        scrollToBottom();

        // Append loading indicator
        const loadingDiv = document.createElement('div');
        loadingDiv.className = 'chat-msg bot loading';
        loadingDiv.innerHTML = '<i class="fas fa-spinner fa-spin me-2 text-primary"></i> PawBuddy is thinking...';
        chatBody.appendChild(loadingDiv);
        scrollToBottom();

        try {
            const res = await fetch('/api/pawbuddy/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message: message })
            });

            const data = await res.json();
            loadingDiv.remove();

            const botDiv = document.createElement('div');
            botDiv.className = 'chat-msg bot';
            botDiv.innerHTML = renderMarkdown(data.reply);
            chatBody.appendChild(botDiv);
            scrollToBottom();
        } catch (err) {
            loadingDiv.remove();
            const errDiv = document.createElement('div');
            errDiv.className = 'chat-msg bot text-danger';
            errDiv.innerHTML = '<i class="fas fa-exclamation-circle me-1"></i> Sorry, PawBuddy had trouble connecting. Please try again.';
            chatBody.appendChild(errDiv);
            scrollToBottom();
        }
    }

    if (sendBtn && chatInput) {
        sendBtn.addEventListener('click', () => {
            sendPawBuddyMessage(chatInput.value);
        });

        chatInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                e.preventDefault();
                sendPawBuddyMessage(chatInput.value);
            }
        });
    }

    quickPrompts.forEach(btn => {
        btn.addEventListener('click', () => {
            const prompt = btn.getAttribute('data-prompt');
            if (prompt) {
                if (chatWindow && !chatWindow.classList.contains('open')) {
                    chatWindow.classList.add('open');
                }
                sendPawBuddyMessage(prompt);
            }
        });
    });
});
