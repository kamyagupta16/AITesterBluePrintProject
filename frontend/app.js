const chatResults = document.getElementById('chat-results');
const userInput = document.getElementById('user-input');
const sendBtn = document.getElementById('send-btn');
const ollamaStatus = document.getElementById('ollama-status');

const API_URL = 'http://127.0.0.1:8001/api/generate';
const MODEL = 'llama3.2:latest';

// Set your prompt template here (will be updated by user)
const PROMPT_TEMPLATE = `
Act as a professional QA Automation Engineer. 
Based on the following input, generate clear, deterministic test cases.
Input: {input}

Format your response as:
Test Case Title: ...
Steps: ...
Expected Result: ...
Code Snippet (if applicable): ...
`;

async function checkStatus() {
    try {
        const response = await fetch('http://127.0.0.1:11434/api/tags');
        if (response.ok) {
            ollamaStatus.textContent = 'Online (' + MODEL + ')';
            ollamaStatus.parentElement.style.color = '#22d3ee';
        } else {
            throw new Error();
        }
    } catch (e) {
        ollamaStatus.textContent = 'Offline (Check CORS)';
        ollamaStatus.parentElement.style.color = '#f87171';
    }
}

function appendMessage(role, text) {
    const div = document.createElement('div');
    div.className = `message ${role}-message`;

    // Simple markdown-ish code block detection
    if (text.includes('```')) {
        const parts = text.split('```');
        text = parts[0] + '<pre class="code-block"><code>' + parts[1] + '</code></pre>' + (parts[2] || '');
        div.innerHTML = text;
    } else {
        div.textContent = text;
    }

    chatResults.appendChild(div);
    chatResults.scrollTop = chatResults.scrollHeight;
}

function formatResponse(text) {
    // Basic Markdown Parser for Phase 4
    let formatted = text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    formatted = formatted.replace(/- (.*?)\n/g, '<li>$1</li>');

    if (formatted.includes('```')) {
        const parts = formatted.split('```');
        let newHtml = '';
        for (let i = 0; i < parts.length; i++) {
            if (i % 2 === 1) {
                const code = parts[i].split('\n').slice(1).join('\n').trim();
                const lang = parts[i].split('\n')[0] || 'code';
                newHtml += `
                <div class="code-block">
                    <div class="code-header">
                        <span>${lang}</span>
                        <button class="copy-btn" onclick="copyCode(this)">Copy</button>
                    </div>
                    <pre><code>${code}</code></pre>
                </div>`;
            } else {
                newHtml += parts[i].replace(/\n/g, '<br>');
            }
        }
        return newHtml;
    }
    return formatted.replace(/\n/g, '<br>');
}

window.copyCode = (btn) => {
    const code = btn.closest('.code-block').querySelector('code').innerText;
    navigator.clipboard.writeText(code);
    btn.textContent = 'Copied!';
    setTimeout(() => btn.textContent = 'Copy', 2000);
};

async function generateTestCases() {
    const input = userInput.value.trim();
    if (!input) return;

    appendMessage('user', input);
    userInput.value = '';
    sendBtn.disabled = true;

    const botMsg = document.createElement('div');
    botMsg.className = 'message bot-message';
    botMsg.innerHTML = `
        <div class="loading-dots">
            <div class="dot"></div>
            <div class="dot"></div>
            <div class="dot"></div>
        </div>
    `;
    chatResults.appendChild(botMsg);
    chatResults.scrollTop = chatResults.scrollHeight;

    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                user_input: input,
                template: PROMPT_TEMPLATE
            })
        });

        if (!response.ok) {
            const errData = await response.json();
            throw new Error(errData.detail || 'Server side error');
        }

        const data = await response.json();
        botMsg.innerHTML = formatResponse(data.output);

    } catch (e) {
        botMsg.textContent = 'Error: ' + e.message;
        botMsg.style.color = '#f87171';
    } finally {
        sendBtn.disabled = false;
        chatResults.scrollTop = chatResults.scrollHeight;
    }
}

sendBtn.addEventListener('click', generateTestCases);
userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') generateTestCases();
});

checkStatus();
setInterval(checkStatus, 5000);
