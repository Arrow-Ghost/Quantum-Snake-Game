/**
 * Main game loop and logic
 */

class QuantumSnakeGame {
    constructor() {
        this.canvas = document.getElementById('game-canvas');
        this.renderer = new GameRenderer(this.canvas);
        this.api = quantumAPI;
        
        this.gameState = null;
        this.currentDirection = DIRECTIONS.RIGHT;
        this.nextDirection = DIRECTIONS.RIGHT;
        this.pendingDirection = DIRECTIONS.RIGHT;
        this.gameLoop = null;
        this.isRunning = false;
        this.lastMoveTime = 0;
        this.movePending = false;
        
        this.setupEventListeners();
        this.init();
    }

    setupEventListeners() {
        // Keyboard controls - immediate response
        document.addEventListener('keydown', (e) => {
            // Prevent default for game keys
            if ([KEY_CODES.ARROW_UP, KEY_CODES.ARROW_DOWN, KEY_CODES.ARROW_LEFT, KEY_CODES.ARROW_RIGHT, KEY_CODES.SPACE].includes(e.code)) {
                e.preventDefault();
            }
            
            if (e.code === KEY_CODES.ARROW_UP && this.currentDirection !== DIRECTIONS.DOWN) {
                this.pendingDirection = DIRECTIONS.UP;
                this.nextDirection = DIRECTIONS.UP;
            } else if (e.code === KEY_CODES.ARROW_DOWN && this.currentDirection !== DIRECTIONS.UP) {
                this.pendingDirection = DIRECTIONS.DOWN;
                this.nextDirection = DIRECTIONS.DOWN;
            } else if (e.code === KEY_CODES.ARROW_LEFT && this.currentDirection !== DIRECTIONS.RIGHT) {
                this.pendingDirection = DIRECTIONS.LEFT;
                this.nextDirection = DIRECTIONS.LEFT;
            } else if (e.code === KEY_CODES.ARROW_RIGHT && this.currentDirection !== DIRECTIONS.LEFT) {
                this.pendingDirection = DIRECTIONS.RIGHT;
                this.nextDirection = DIRECTIONS.RIGHT;
            } else if (e.code === KEY_CODES.SPACE) {
                this.measure();
            } else if (e.code.toLowerCase() === KEY_CODES.R.toLowerCase()) {
                this.reset();
            }
        });
        
        // Restart button
        const restartBtn = document.getElementById('restart-btn');
        if (restartBtn) {
            restartBtn.addEventListener('click', () => {
                this.reset();
            });
        }
        
        // Difficulty selector
        const difficultySelect = document.getElementById('difficulty-select');
        if (difficultySelect) {
            difficultySelect.addEventListener('change', (e) => {
                this.difficulty = parseInt(e.target.value);
                this.reset();
            });
        }
        
        // Rules toggle
        const rulesToggle = document.getElementById('rules-toggle');
        const rulesContent = document.getElementById('rules-content');
        if (rulesToggle && rulesContent) {
            rulesToggle.addEventListener('click', () => {
                rulesContent.classList.toggle('hidden');
                rulesToggle.textContent = rulesContent.classList.contains('hidden') ? 'Show Rules' : 'Hide Rules';
            });
        }
        
        // H key to toggle rules
        document.addEventListener('keydown', (e) => {
            if (e.code === 'KeyH' && rulesToggle && rulesContent) {
                rulesContent.classList.toggle('hidden');
                rulesToggle.textContent = rulesContent.classList.contains('hidden') ? 'Show Rules' : 'Hide Rules';
            }
        });
        
        this.difficulty = 1;
    }

    async init() {
        try {
            // Initialize game state
            await this.api.resetGame();
            await this.loadGameState();
            this.start();
        } catch (error) {
            console.error('Failed to initialize game:', error);
            alert('Failed to connect to quantum backend. Make sure the server is running on port 3000.');
        }
    }

    async loadGameState() {
        try {
            const response = await this.api.getGameState();
            if (response.success) {
                this.gameState = response;
                
                // Check for game over
                if (response.game_over) {
                    this.gameOver();
                }
            }
        } catch (error) {
            console.error('Failed to load game state:', error);
        }
    }

    async move() {
        if (!this.isRunning || this.movePending) return;
        
        const currentTime = Date.now();
        if (currentTime - this.lastMoveTime < GAME_SPEED) {
            return;
        }
        
        // Apply pending direction immediately for responsiveness
        if (this.pendingDirection && 
            (this.pendingDirection[0] !== this.currentDirection[0] || 
             this.pendingDirection[1] !== this.currentDirection[1])) {
            this.currentDirection = this.pendingDirection;
        } else {
            this.currentDirection = this.nextDirection;
        }
        
        this.lastMoveTime = currentTime;
        this.movePending = true;
        
        try {
            // Move player snake
            const moveResult = await this.api.move(this.currentDirection);
            
            if (moveResult.success) {
                // Check for game over
                if (moveResult.game_over) {
                    this.gameOver();
                    this.movePending = false;
                    return;
                }
                
                // Check collisions in parallel for better performance
                await Promise.all([
                    this.checkFoodCollision(),
                    this.checkGateCollision()
                ]);
                
                // Update AI (non-blocking)
                this.api.updateAI().catch(err => console.error('AI update error:', err));
                
                // Reload game state
                await this.loadGameState();
                
                // Update score (non-blocking)
                this.updateScore().catch(err => console.error('Score update error:', err));
            }
        } catch (error) {
            console.error('Move error:', error);
        } finally {
            this.movePending = false;
        }
    }

    async checkFoodCollision() {
        if (!this.gameState || !this.gameState.player) return;
        
        const headPos = this.gameState.player.position || this.gameState.player.body[0];
        if (!headPos) return;
        
        // Check if head is at any food position (client-side quick check)
        if (this.gameState.food && this.gameState.food.positions) {
            const foodAtHead = this.gameState.food.positions.some(pos => 
                pos[0] === headPos[0] && pos[1] === headPos[1]
            );
            
            if (foodAtHead) {
                try {
                    const result = await this.api.eatFood(headPos);
                    if (result.success && result.eaten) {
                        // Food eaten - add particle effect
                        this.renderer.addFoodParticles(headPos);
                        
                        // Food eaten - trigger measurement if in superposition
                        if (!this.gameState.player.is_measured) {
                            await this.measure('food_eaten');
                        } else {
                            // Reload game state immediately to update food positions
                            await this.loadGameState();
                        }
                    }
                } catch (error) {
                    console.error('Food collision check error:', error);
                }
            }
        }
    }

    async checkGateCollision() {
        if (!this.gameState || !this.gameState.player) return;
        
        const headPos = this.gameState.player.position || this.gameState.player.body[0];
        if (!headPos) return;
        
        try {
            const result = await this.api.collectGate(headPos);
            if (result.success && result.gate_type) {
                // Gate collected - trigger animation
                this.renderer.triggerGateCollection(headPos, result.gate_type);
            }
        } catch (error) {
            console.error('Gate collision check error:', error);
        }
    }

    async measure(trigger = 'player_triggered') {
        try {
            const result = await this.api.measure(trigger);
            if (result.success) {
                // Trigger collapse animation
                this.renderer.triggerCollapse();
                
                // Check for game over
                if (result.game_over) {
                    this.gameOver();
                } else {
                    await this.loadGameState();
                }
            }
        } catch (error) {
            console.error('Measure error:', error);
        }
    }

    async updateScore() {
        try {
            const scoreData = await this.api.getScore();
            if (scoreData.success) {
                // Score is updated in renderer via game state
            }
        } catch (error) {
            console.error('Update score error:', error);
        }
    }

    gameOver() {
        this.isRunning = false;
        if (this.gameLoop) {
            cancelAnimationFrame(this.gameLoop);
        }
        
        // Show game over screen
        const gameOverEl = document.getElementById('game-over');
        const finalScoreEl = document.getElementById('final-score');
        const finalLengthEl = document.getElementById('final-length');
        const finalGatesEl = document.getElementById('final-gates');
        
        if (gameOverEl) {
            gameOverEl.classList.remove('hidden');
        }
        
        if (this.gameState) {
            const score = this.gameState.score || {};
            if (finalScoreEl) {
                finalScoreEl.textContent = Math.floor(score.expected_score || score.base_score || 0);
            }
            if (finalLengthEl && this.gameState.player) {
                finalLengthEl.textContent = this.gameState.player.body ? this.gameState.player.body.length : 0;
            }
            if (finalGatesEl && this.gameState.gates) {
                finalGatesEl.textContent = this.gameState.gates.gates_collected || 0;
            }
        }
    }

    async reset() {
        this.isRunning = false;
        if (this.gameLoop) {
            cancelAnimationFrame(this.gameLoop);
        }
        
        // Hide game over screen
        const gameOverEl = document.getElementById('game-over');
        if (gameOverEl) {
            gameOverEl.classList.add('hidden');
        }
        
        // Reset game state
        this.currentDirection = DIRECTIONS.RIGHT;
        this.nextDirection = DIRECTIONS.RIGHT;
        this.pendingDirection = DIRECTIONS.RIGHT;
        this.lastMoveTime = 0;
        this.movePending = false;
        
        // Reset backend with difficulty
        const difficulty = this.difficulty || 1;
        await this.api.resetGame(difficulty);
        await this.loadGameState();
        
        // Update difficulty display
        this.updateDifficultyDisplay();
        
        // Restart game loop
        this.start();
    }
    
    updateDifficultyDisplay() {
        const difficultyNames = ['Easy', 'Medium', 'Hard', 'Expert', 'Quantum Master'];
        const difficultyEl = document.getElementById('current-difficulty');
        if (difficultyEl) {
            difficultyEl.textContent = difficultyNames[this.difficulty - 1] || 'Easy';
        }
    }

    start() {
        this.isRunning = true;
        this.gameLoop = requestAnimationFrame(() => this.loop());
    }

    async loop() {
        if (!this.isRunning) return;
        
        // Render first for smooth visuals (even if move hasn't completed)
        this.renderer.render(this.gameState);
        
        // Move snake (non-blocking for smoother rendering)
        this.move().catch(err => console.error('Move error in loop:', err));
        
        // Continue loop at 60fps for smooth rendering
        this.gameLoop = requestAnimationFrame(() => this.loop());
    }
}

// Initialize game when page loads
let game;
window.addEventListener('DOMContentLoaded', () => {
    game = new QuantumSnakeGame();
});

