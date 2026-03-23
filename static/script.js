document.addEventListener('DOMContentLoaded', () => {
    const inputElem = document.getElementById('user-input');
    inputElem.focus();

    // attach submit handler once DOM is ready
    const chatForm = document.getElementById('chat-form');
    if (chatForm) {
        chatForm.addEventListener('submit', sendMessage);
    } else {
        console.error('Chat form element not found');
    }
});

async function sendMessage(event) {
    event.preventDefault();
    console.log('sendMessage triggered');

    const inputElem = document.getElementById('user-input');
    const message = inputElem.value.trim();
    if (!message) return;

    console.log('User message:', message);
    appendMessage('user', message);
    inputElem.value = '';
    inputElem.disabled = true;

    // show a temporary typing indicator
    const typingIndicator = document.createElement('div');
    typingIndicator.id = 'typing-indicator';
    typingIndicator.classList.add('chat-message', 'bot');
    typingIndicator.textContent = 'Typing...';
    document.getElementById('chat-window').appendChild(typingIndicator);
    document.getElementById('chat-window').scrollTop = document.getElementById('chat-window').scrollHeight;

    try {
        const resp = await fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message })
        });
        if (!resp.ok) {
            console.error('Network response was not ok', resp.status, resp.statusText);
            throw new Error('Network response not ok');
        }
        const data = await resp.json();
        console.log('Server response:', data);
        removeTypingIndicator();
        appendMessage('bot', data.response);
    } catch (err) {
        console.error('Error during fetch:', err);
        removeTypingIndicator();
        appendMessage('bot', 'Sorry, something went wrong.');
    } finally {
        inputElem.disabled = false;
        inputElem.focus();
    }
    return false; // defensive
}

function removeTypingIndicator() {
    const el = document.getElementById('typing-indicator');
    if (el) el.remove();
}

function appendMessage(sender, text) {
    const chatWindow = document.getElementById('chat-window');
    const div = document.createElement('div');
    div.classList.add('chat-message', sender);
    
    const messageText = document.createElement('span');
    messageText.textContent = text;
    div.appendChild(messageText);
    
    const timestamp = document.createElement('span');
    timestamp.classList.add('timestamp');
    const now = new Date();
    timestamp.textContent = now.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
    div.appendChild(timestamp);
    
    chatWindow.appendChild(div);
    chatWindow.scrollTop = chatWindow.scrollHeight;
    
    // persist chat contents
    try {
        localStorage.setItem('chatContent', chatWindow.innerHTML);
    } catch (e) {
        console.warn('Unable to save chat to localStorage', e);
    }
}

// on load, restore previous chat if available
function restoreChat() {
    const chatWindow = document.getElementById('chat-window');
    const saved = localStorage.getItem('chatContent');
    if (saved) {
        chatWindow.innerHTML = saved;
        chatWindow.scrollTop = chatWindow.scrollHeight;
    }
}

// call restoreChat when script loads (after DOM ready)
window.addEventListener('DOMContentLoaded', restoreChat);
