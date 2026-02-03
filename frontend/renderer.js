/**
 * Canvas rendering for quantum snake game
 */

class GameRenderer {
    constructor(canvas) {
        this.canvas = canvas;
        this.ctx = canvas.getContext('2d');
        this.animations = new QuantumAnimations(canvas);
        
        // Set canvas size
        this.canvas.width = CANVAS_WIDTH;
        this.canvas.height = CANVAS_HEIGHT;
    }

    /**
     * Clear canvas
     */
    clear() {
        this.ctx.fillStyle = COLORS.BACKGROUND;
        this.ctx.fillRect(0, 0, this.canvas.width, this.canvas.height);
    }

    /**
     * Draw grid
     */
    drawGrid() {
        this.ctx.strokeStyle = COLORS.GRID;
        this.ctx.lineWidth = 0.5;
        
        for (let x = 0; x <= GRID_WIDTH; x++) {
            this.ctx.beginPath();
            this.ctx.moveTo(x * CELL_SIZE, 0);
            this.ctx.lineTo(x * CELL_SIZE, this.canvas.height);
            this.ctx.stroke();
        }
        
        for (let y = 0; y <= GRID_HEIGHT; y++) {
            this.ctx.beginPath();
            this.ctx.moveTo(0, y * CELL_SIZE);
            this.ctx.lineTo(this.canvas.width, y * CELL_SIZE);
            this.ctx.stroke();
        }
    }

    /**
     * Draw snake with quantum superposition visualization
     */
    drawSnake(snakeData) {
        if (!snakeData) return;
        
        const { body, is_measured, superposition, position } = snakeData;
        
        // Draw body segments with gradient effect
        for (let i = 0; i < body.length; i++) {
            const [x, y] = body[i];
            const alpha = 0.7 + (i / body.length) * 0.3; // Head is brighter
            
            this.ctx.save();
            this.ctx.globalAlpha = alpha;
            
            // Draw rounded rectangle for smoother look
            const padding = 2;
            const radius = 3;
            const rx = x * CELL_SIZE + padding;
            const ry = y * CELL_SIZE + padding;
            const rw = CELL_SIZE - padding * 2;
            const rh = CELL_SIZE - padding * 2;
            
            this.ctx.fillStyle = COLORS.SNAKE;
            this.ctx.beginPath();
            this.ctx.moveTo(rx + radius, ry);
            this.ctx.lineTo(rx + rw - radius, ry);
            this.ctx.quadraticCurveTo(rx + rw, ry, rx + rw, ry + radius);
            this.ctx.lineTo(rx + rw, ry + rh - radius);
            this.ctx.quadraticCurveTo(rx + rw, ry + rh, rx + rw - radius, ry + rh);
            this.ctx.lineTo(rx + radius, ry + rh);
            this.ctx.quadraticCurveTo(rx, ry + rh, rx, ry + rh - radius);
            this.ctx.lineTo(rx, ry + radius);
            this.ctx.quadraticCurveTo(rx, ry, rx + radius, ry);
            this.ctx.closePath();
            this.ctx.fill();
            
            this.ctx.restore();
        }
        
        // Draw head with superposition
        if (!is_measured && superposition && Object.keys(superposition).length > 0) {
            // Draw all possible head positions with probability-based opacity
            const positions = [];
            for (const [posStr, prob] of Object.entries(superposition)) {
                const pos = parsePositionString(posStr);
                positions.push(pos);
                
                this.ctx.save();
                const alpha = prob * QUANTUM_EFFECTS.SUPERPOSITION_OPACITY;
                this.ctx.globalAlpha = alpha;
                this.ctx.fillStyle = COLORS.SNAKE_SUPERPOSITION;
                
                // Draw rounded rectangle
                const rx = pos[0] * CELL_SIZE + 3;
                const ry = pos[1] * CELL_SIZE + 3;
                const rw = CELL_SIZE - 6;
                const rh = CELL_SIZE - 6;
                const r = 4;
                
                this.ctx.beginPath();
                this.ctx.moveTo(rx + r, ry);
                this.ctx.lineTo(rx + rw - r, ry);
                this.ctx.quadraticCurveTo(rx + rw, ry, rx + rw, ry + r);
                this.ctx.lineTo(rx + rw, ry + rh - r);
                this.ctx.quadraticCurveTo(rx + rw, ry + rh, rx + rw - r, ry + rh);
                this.ctx.lineTo(rx + r, ry + rh);
                this.ctx.quadraticCurveTo(rx, ry + rh, rx, ry + rh - r);
                this.ctx.lineTo(rx, ry + r);
                this.ctx.quadraticCurveTo(rx, ry, rx + r, ry);
                this.ctx.closePath();
                this.ctx.fill();
                this.ctx.restore();
                
                // Add glow for high probability positions
                if (prob > 0.3) {
                    this.animations.addGlow(pos, COLORS.SNAKE_SUPERPOSITION, prob * 0.6, 1200);
                }
            }
            
            // Add superposition blur animation
            this.animations.addSuperpositionBlur(positions, 0.6, 2000);
        } else {
            // Draw measured head with highlight
            const headPos = position || body[0];
            if (headPos) {
                const [x, y] = headPos;
                
                // Draw head with glow
                this.ctx.save();
                const hx = x * CELL_SIZE + 1;
                const hy = y * CELL_SIZE + 1;
                const hw = CELL_SIZE - 2;
                const hh = CELL_SIZE - 2;
                const hr = 4;
                
                this.ctx.fillStyle = COLORS.SNAKE;
                this.ctx.beginPath();
                this.ctx.moveTo(hx + hr, hy);
                this.ctx.lineTo(hx + hw - hr, hy);
                this.ctx.quadraticCurveTo(hx + hw, hy, hx + hw, hy + hr);
                this.ctx.lineTo(hx + hw, hy + hh - hr);
                this.ctx.quadraticCurveTo(hx + hw, hy + hh, hx + hw - hr, hy + hh);
                this.ctx.lineTo(hx + hr, hy + hh);
                this.ctx.quadraticCurveTo(hx, hy + hh, hx, hy + hh - hr);
                this.ctx.lineTo(hx, hy + hr);
                this.ctx.quadraticCurveTo(hx, hy, hx + hr, hy);
                this.ctx.closePath();
                this.ctx.fill();
                
                // Add inner highlight
                this.ctx.fillStyle = 'rgba(255, 255, 255, 0.3)';
                const hix = x * CELL_SIZE + 3;
                const hiy = y * CELL_SIZE + 3;
                const hiw = CELL_SIZE - 6;
                const hih = CELL_SIZE - 6;
                const hir = 2;
                
                this.ctx.beginPath();
                this.ctx.moveTo(hix + hir, hiy);
                this.ctx.lineTo(hix + hiw - hir, hiy);
                this.ctx.quadraticCurveTo(hix + hiw, hiy, hix + hiw, hiy + hir);
                this.ctx.lineTo(hix + hiw, hiy + hih - hir);
                this.ctx.quadraticCurveTo(hix + hiw, hiy + hih, hix + hiw - hir, hiy + hih);
                this.ctx.lineTo(hix + hir, hiy + hih);
                this.ctx.quadraticCurveTo(hix, hiy + hih, hix, hiy + hih - hir);
                this.ctx.lineTo(hix, hiy + hir);
                this.ctx.quadraticCurveTo(hix, hiy, hix + hir, hiy);
                this.ctx.closePath();
                this.ctx.fill();
                this.ctx.restore();
            }
        }
    }

    /**
     * Draw AI snake
     */
    drawAISnake(aiData) {
        if (!aiData || !aiData.body) return;
        
        this.ctx.fillStyle = COLORS.AI_SNAKE;
        for (const [x, y] of aiData.body) {
            this.ctx.fillRect(
                x * CELL_SIZE + 1,
                y * CELL_SIZE + 1,
                CELL_SIZE - 2,
                CELL_SIZE - 2
            );
        }
    }

    /**
     * Draw food with entanglement visualization
     */
    drawFood(foodData) {
        if (!foodData) return;
        
        const { positions, probabilities } = foodData;
        
        // Draw food positions
        for (const pos of positions) {
            const [x, y] = pos;
            
            // Check if this position has probability data (entangled)
            const posStr = `(${x}, ${y})`;
            const prob = probabilities && probabilities[posStr] ? probabilities[posStr] : 1.0;
            
            const centerX = x * CELL_SIZE + CELL_SIZE / 2;
            const centerY = y * CELL_SIZE + CELL_SIZE / 2;
            const radius = CELL_SIZE / 2 - 3;
            
            this.ctx.save();
            this.ctx.globalAlpha = prob;
            
            if (prob < 1.0) {
                // Entangled food - use different color with pulsing effect
                const time = Date.now() / 500;
                const pulse = 0.8 + Math.sin(time) * 0.2;
                this.ctx.globalAlpha = prob * pulse;
                this.ctx.fillStyle = COLORS.FOOD_ENTANGLED;
                // Add glow to show uncertainty
                this.animations.addGlow(pos, COLORS.FOOD_ENTANGLED, prob * 0.4, 1500);
            } else {
                this.ctx.fillStyle = COLORS.FOOD;
            }
            
            // Draw food as circle with gradient
            const gradient = this.ctx.createRadialGradient(
                centerX - radius * 0.3, centerY - radius * 0.3, 0,
                centerX, centerY, radius
            );
            gradient.addColorStop(0, this.ctx.fillStyle);
            gradient.addColorStop(1, this.ctx.fillStyle.replace(')', ', 0.8)').replace('rgb', 'rgba'));
            
            this.ctx.fillStyle = gradient;
            this.ctx.beginPath();
            this.ctx.arc(centerX, centerY, radius, 0, Math.PI * 2);
            this.ctx.fill();
            
            // Add inner highlight
            this.ctx.fillStyle = 'rgba(255, 255, 255, 0.4)';
            this.ctx.beginPath();
            this.ctx.arc(centerX - radius * 0.3, centerY - radius * 0.3, radius * 0.4, 0, Math.PI * 2);
            this.ctx.fill();
            
            this.ctx.restore();
        }
    }

    /**
     * Draw quantum gates with symbols and difficulty indicators
     */
    drawGates(gatesData) {
        if (!gatesData || !gatesData.gates) return;
        
        for (const gate of gatesData.gates) {
            const [x, y] = gate.position;
            const centerX = x * CELL_SIZE + CELL_SIZE / 2;
            const centerY = y * CELL_SIZE + CELL_SIZE / 2;
            
            const gateColor = gate.color || '#ffffff';
            const difficultyColor = gate.difficulty_color || '#00ff00';
            const symbol = gate.symbol || gate.type.toUpperCase();
            
            // Draw gate background with difficulty border
            this.ctx.save();
            
            // Outer ring for difficulty
            this.ctx.strokeStyle = difficultyColor;
            this.ctx.lineWidth = 2;
            this.ctx.beginPath();
            this.ctx.arc(centerX, centerY, CELL_SIZE / 2 - 2, 0, Math.PI * 2);
            this.ctx.stroke();
            
            // Gate body
            this.ctx.fillStyle = gateColor;
            this.ctx.beginPath();
            this.ctx.arc(centerX, centerY, CELL_SIZE / 2 - 4, 0, Math.PI * 2);
            this.ctx.fill();
            
            // Draw gate symbol
            this.ctx.fillStyle = '#000000';
            this.ctx.font = `bold ${CELL_SIZE / 2}px 'Courier New', monospace`;
            this.ctx.textAlign = 'center';
            this.ctx.textBaseline = 'middle';
            this.ctx.fillText(symbol, centerX, centerY);
            
            this.ctx.restore();
            
            // Add glow effect
            this.animations.addGlow([x, y], gateColor, 0.5, 2000);
            
            // Draw uses remaining indicator if applicable
            if (gate.uses_remaining !== undefined && gate.uses_remaining > 0) {
                this.ctx.fillStyle = '#ffffff';
                this.ctx.font = '8px monospace';
                this.ctx.textAlign = 'right';
                this.ctx.textBaseline = 'top';
                this.ctx.fillText(
                    gate.uses_remaining.toString(),
                    x * CELL_SIZE + CELL_SIZE - 2,
                    y * CELL_SIZE + 2
                );
            }
        }
    }

    /**
     * Update UI with game state
     */
    updateUI(gameState) {
        if (!gameState) return;
        
        const player = gameState.player;
        if (player) {
            // Update entropy
            const entropyEl = document.getElementById('entropy');
            if (entropyEl) {
                entropyEl.textContent = player.entropy ? player.entropy.toFixed(2) : '0.00';
            }
            
            // Update superposition status
            const superpositionEl = document.getElementById('superposition');
            if (superpositionEl) {
                superpositionEl.textContent = player.is_measured ? 'Measured' : 'Superposition';
                superpositionEl.style.color = player.is_measured ? '#888' : '#00ff88';
            }
            
            // Update active gates
            const gatesEl = document.getElementById('active-gates');
            if (gatesEl) {
                const activeGates = player.active_gates || {};
                const gateNames = Object.keys(activeGates);
                gatesEl.textContent = gateNames.length > 0 ? gateNames.join(', ') : 'None';
            }
        }
        
        // Update score
        const scoreData = gameState.score || {};
        const baseScoreEl = document.getElementById('base-score');
        if (baseScoreEl) {
            baseScoreEl.textContent = scoreData.base_score || 0;
        }
        
        const expectedScoreEl = document.getElementById('expected-score');
        if (expectedScoreEl) {
            expectedScoreEl.textContent = Math.floor(scoreData.expected_score || 0);
        }
        
        const lengthEl = document.getElementById('snake-length');
        if (lengthEl && gameState.player) {
            lengthEl.textContent = gameState.player.body ? gameState.player.body.length : 3;
        }
        
        // Update gates collected
        const gatesCollectedEl = document.getElementById('gates-collected');
        if (gatesCollectedEl && gameState.gates) {
            gatesCollectedEl.textContent = gameState.gates.gates_collected || 0;
        }
    }

    /**
     * Render complete game frame
     */
    render(gameState) {
        // Clear and draw grid
        this.clear();
        this.drawGrid();
        
        // Draw game elements
        if (gameState) {
            this.drawFood(gameState.food);
            this.drawGates(gameState.gates);
            this.drawAISnake(gameState.ai);
            this.drawSnake(gameState.player);
        }
        
        // Render animations
        this.animations.update();
        this.animations.render(CELL_SIZE);
        
        // Update UI
        this.updateUI(gameState);
    }

    /**
     * Trigger collapse animation
     */
    triggerCollapse() {
        this.animations.addCollapseShake(300);
    }

    /**
     * Trigger gate collection animation
     */
    triggerGateCollection(position, gateType) {
        this.animations.addGateEffect(position, gateType, 800);
    }

    /**
     * Add food collection particle effect
     */
    addFoodParticles(position) {
        this.animations.addFoodParticles(position, 500);
    }
}

