document.addEventListener('DOMContentLoaded', () => {
    const setupScreen = document.getElementById('setup-screen');
    const gameScreen = document.getElementById('game-screen');
    const gameOverScreen = document.getElementById('game-over-screen');

    const playerCountInput = document.getElementById('player-count');
    const playerInputsDiv = document.getElementById('player-inputs');
    const startBtn = document.getElementById('start-btn');

    const currentRoundSpan = document.getElementById('current-round');
    const currentPlayerNameSpan = document.getElementById('current-player-name');
    const scoreList = document.getElementById('score-list');
    const diceElement = document.getElementById('dice');
    const turnScoreSpan = document.getElementById('turn-score');
    const chancesUsedSpan = document.getElementById('chances-used');
    const rollBtn = document.getElementById('roll-btn');
    const holdBtn = document.getElementById('hold-btn');
    const messageArea = document.getElementById('message-area');
    const logList = document.getElementById('log-list');
    const winnerDisplay = document.getElementById('winner-display');
    const restartBtn = document.getElementById('restart-btn');

    // Setup Screen Logic
    function updatePlayerInputs() {
        const count = parseInt(playerCountInput.value);
        playerInputsDiv.innerHTML = '';
        for (let i = 1; i <= count; i++) {
            const div = document.createElement('div');
            div.className = 'input-group';
            div.innerHTML = `
                <label>Player ${i} Name:</label>
                <input type="text" class="player-name-input" value="Player ${i}" required>
            `;
            playerInputsDiv.appendChild(div);
        }
    }

    playerCountInput.addEventListener('change', updatePlayerInputs);
    updatePlayerInputs(); // Init

    startBtn.addEventListener('click', async () => {
        const inputs = document.querySelectorAll('.player-name-input');
        const players = Array.from(inputs).map(input => input.value.trim()).filter(n => n);

        if (players.length < 2) {
            alert("Please enter at least 2 player names.");
            return;
        }

        try {
            const response = await fetch('/api/start', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ players })
            });
            const state = await response.json();
            updateUI(state);
            showScreen(gameScreen);
        } catch (error) {
            console.error('Error starting game:', error);
        }
    });

    // Game Logic
    rollBtn.addEventListener('click', async () => {
        rollBtn.disabled = true;
        holdBtn.disabled = true;
        messageArea.textContent = '';
        diceElement.classList.add('rolling');
        diceElement.textContent = '?';

        try {
            // Simulate roll delay for effect
            await new Promise(r => setTimeout(r, 500));

            const response = await fetch('/api/roll', { method: 'POST' });
            const state = await response.json();

            diceElement.classList.remove('rolling');

            if (state.roll_result) {
                diceElement.textContent = state.roll_result.rolled;
                if (state.roll_result.rolled === 1) {
                    messageArea.textContent = "Rolled a 1! Turn lost.";
                    diceElement.style.color = 'var(--danger-color)';
                } else {
                    diceElement.style.color = 'black';
                }
            }

            updateUI(state);
        } catch (error) {
            console.error('Error rolling:', error);
        } finally {
            // Re-enable buttons if game not over and turn active
            // Note: updateUI handles button state based on game state, 
            // but we need to ensure we don't leave them disabled if error
            if (!diceElement.classList.contains('rolling')) {
                // Logic handled in updateUI mostly
            }
        }
    });

    holdBtn.addEventListener('click', async () => {
        try {
            const response = await fetch('/api/hold', { method: 'POST' });
            const state = await response.json();
            messageArea.textContent = "Held score.";
            updateUI(state);
        } catch (error) {
            console.error('Error holding:', error);
        }
    });

    restartBtn.addEventListener('click', () => {
        showScreen(setupScreen);
    });

    function updateUI(state) {
        if (state.game_over) {
            showScreen(gameOverScreen);
            winnerDisplay.textContent = state.winner;
            return;
        }

        currentRoundSpan.textContent = state.current_round;
        currentPlayerNameSpan.textContent = state.current_player;
        turnScoreSpan.textContent = state.current_turn_score;
        chancesUsedSpan.textContent = state.chances_taken;

        // Update Scores
        scoreList.innerHTML = '';
        for (const [player, score] of Object.entries(state.scores)) {
            const li = document.createElement('li');
            li.textContent = `${player}: ${score}`;
            if (player === state.current_player) {
                li.classList.add('current-player-highlight');
            }
            scoreList.appendChild(li);
        }

        // Update Logs
        logList.innerHTML = '';
        state.logs.slice().reverse().forEach(log => {
            const li = document.createElement('li');
            li.textContent = log;
            logList.appendChild(li);
        });

        // Button States
        const canRoll = state.chances_taken < state.max_chances;
        rollBtn.disabled = !canRoll;
        holdBtn.disabled = false; // Always can hold unless game over (handled above)

        if (state.roll_result && state.roll_result.rolled === 1) {
            // If just rolled 1, buttons might briefly be disabled by click handler, 
            // but next state update (which this is) should reset them for NEXT player.
            // Actually, if rolled 1, backend switches player immediately.
            // So this state is for the NEW player.
            diceElement.style.color = 'black'; // Reset color for new player
        }
    }

    function showScreen(screen) {
        document.querySelectorAll('.screen').forEach(s => {
            s.classList.remove('active');
            s.classList.add('hidden');
        });
        screen.classList.remove('hidden');
        screen.classList.add('active');
    }
});
