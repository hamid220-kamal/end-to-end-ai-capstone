document.addEventListener('DOMContentLoaded', () => {
    const statusIndicator = document.getElementById('auth-status');
    const inputField = document.getElementById('command-input');
    const sendBtn = document.getElementById('send-btn');
    const logOutput = document.getElementById('log-output');

    let isAuthenticated = false;

    // Polling for Authentication Status
    setInterval(() => {
        fetch('/status')
            .then(response => response.json())
            .then(data => {
                if (data.authenticated && !isAuthenticated) {
                    isAuthenticated = true;
                    unlockTerminal(data.user);
                } else if (!data.authenticated && isAuthenticated) {
                    isAuthenticated = false;
                    lockTerminal();
                }
            })
            .catch(err => console.error(err));
    }, 1000);

    function unlockTerminal(user) {
        statusIndicator.textContent = `ACCESS GRANTED: ${user}`;
        statusIndicator.classList.add('granted');
        inputField.disabled = false;
        sendBtn.disabled = false;
        addLog(`> Biometric verification successful. Welcome, ${user}.`);
    }

    function lockTerminal() {
        statusIndicator.textContent = "SCANNING...";
        statusIndicator.classList.remove('granted');
        inputField.disabled = true;
        sendBtn.disabled = true;
        addLog(`> User lost. Locking terminal...`);
    }

    function addLog(msg, type = 'system') {
        const p = document.createElement('p');
        p.textContent = msg;
        p.className = type === 'user' ? 'user-msg' : 'system-msg';
        logOutput.appendChild(p);
        logOutput.scrollTop = logOutput.scrollHeight;
    }

    // Command Handling
    sendBtn.addEventListener('click', sendCommand);
    inputField.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') sendCommand();
    });

    function sendCommand() {
        const command = inputField.value.trim();
        if (!command) return;

        addLog(command, 'user');
        inputField.value = '';

        fetch('/command', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ command: command })
        })
            .then(response => response.json())
            .then(data => {
                addLog(`> ${data.response}`);
            })
            .catch(err => {
                addLog(`> Error: ${err}`);
            });
    }
});
