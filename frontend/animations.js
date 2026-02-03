/**
 * Animation and visual effects for quantum states
 */

class QuantumAnimations {
    constructor(canvas) {
        this.canvas = canvas;
        this.ctx = canvas.getContext('2d');
        this.activeAnimations = [];
    }

    /**
     * Add glow effect to position
     */
    addGlow(position, color, intensity = 0.5, duration = 1000) {
        const animation = {
            type: 'glow',
            position,
            color,
            intensity,
            startTime: Date.now(),
            duration,
            active: true
        };
        this.activeAnimations.push(animation);
        return animation;
    }

    /**
     * Add superposition blur effect
     */
    addSuperpositionBlur(positions, opacity = 0.6, duration = 2000) {
        const animation = {
            type: 'superposition',
            positions,
            opacity,
            startTime: Date.now(),
            duration,
            active: true
        };
        this.activeAnimations.push(animation);
        return animation;
    }

    /**
     * Add collapse shake effect
     */
    addCollapseShake(duration = 300) {
        const animation = {
            type: 'shake',
            startTime: Date.now(),
            duration,
            active: true
        };
        this.activeAnimations.push(animation);
        
        // Apply CSS shake class
        this.canvas.parentElement.classList.add('collapse-shake');
        setTimeout(() => {
            this.canvas.parentElement.classList.remove('collapse-shake');
        }, duration);
        
        return animation;
    }

    /**
     * Add tunneling effect
     */
    addTunnelingEffect(fromPos, toPos, probability, duration = 500) {
        const animation = {
            type: 'tunneling',
            fromPos,
            toPos,
            probability,
            startTime: Date.now(),
            duration,
            active: true
        };
        this.activeAnimations.push(animation);
        return animation;
    }

    /**
     * Add gate collection effect
     */
    addGateEffect(position, gateType, duration = 800) {
        const animation = {
            type: 'gate',
            position,
            gateType,
            startTime: Date.now(),
            duration,
            active: true
        };
        this.activeAnimations.push(animation);
        return animation;
    }

    /**
     * Add food collection particle effect
     */
    addFoodParticles(position, duration = 500) {
        const animation = {
            type: 'food_particles',
            position,
            particles: [],
            startTime: Date.now(),
            duration,
            active: true
        };
        
        // Create 8 particles in a circle
        for (let i = 0; i < 8; i++) {
            const angle = (i / 8) * Math.PI * 2;
            animation.particles.push({
                angle,
                distance: 0,
                speed: 2 + Math.random() * 2,
                size: 3 + Math.random() * 3,
                alpha: 1
            });
        }
        
        this.activeAnimations.push(animation);
        return animation;
    }

    /**
     * Update and render all active animations
     */
    update() {
        const currentTime = Date.now();
        
        // Remove expired animations
        this.activeAnimations = this.activeAnimations.filter(anim => {
            const elapsed = currentTime - anim.startTime;
            return elapsed < anim.duration;
        });
    }

    /**
     * Render glow effect
     */
    renderGlow(animation, cellSize) {
        const currentTime = Date.now();
        const elapsed = currentTime - animation.startTime;
        const progress = Math.min(elapsed / animation.duration, 1);
        const intensity = animation.intensity * (1 - progress);
        
        const [x, y] = animation.position;
        const centerX = x * cellSize + cellSize / 2;
        const centerY = y * cellSize + cellSize / 2;
        
        // Create radial gradient
        const gradient = this.ctx.createRadialGradient(
            centerX, centerY, 0,
            centerX, centerY, cellSize * 2
        );
        gradient.addColorStop(0, animation.color + Math.floor(intensity * 255).toString(16).padStart(2, '0'));
        gradient.addColorStop(1, animation.color + '00');
        
        this.ctx.fillStyle = gradient;
        this.ctx.fillRect(
            centerX - cellSize * 2,
            centerY - cellSize * 2,
            cellSize * 4,
            cellSize * 4
        );
    }

    /**
     * Render superposition blur
     */
    renderSuperposition(animation, cellSize) {
        const elapsed = Date.now() - animation.startTime;
        const progress = Math.min(elapsed / animation.duration, 1);
        const opacity = animation.opacity * (1 - progress * 0.5);
        
        this.ctx.save();
        this.ctx.globalAlpha = opacity;
        
        for (const pos of animation.positions) {
            const [x, y] = pos;
            this.ctx.fillStyle = COLORS.SNAKE_SUPERPOSITION;
            this.ctx.fillRect(
                x * cellSize + 2,
                y * cellSize + 2,
                cellSize - 4,
                cellSize - 4
            );
        }
        
        this.ctx.restore();
    }

    /**
     * Render tunneling effect
     */
    renderTunneling(animation, cellSize) {
        const elapsed = Date.now() - animation.startTime;
        const progress = Math.min(elapsed / animation.duration, 1);
        
        const [fromX, fromY] = animation.fromPos;
        const [toX, toY] = animation.toPos;
        
        const currentX = fromX + (toX - fromX) * progress;
        const currentY = fromY + (toY - fromY) * progress;
        
        // Draw tunneling path
        this.ctx.strokeStyle = COLORS.SNAKE_SUPERPOSITION;
        this.ctx.lineWidth = 2;
        this.ctx.setLineDash([5, 5]);
        this.ctx.beginPath();
        this.ctx.moveTo(
            fromX * cellSize + cellSize / 2,
            fromY * cellSize + cellSize / 2
        );
        this.ctx.lineTo(
            currentX * cellSize + cellSize / 2,
            currentY * cellSize + cellSize / 2
        );
        this.ctx.stroke();
        this.ctx.setLineDash([]);
        
        // Draw probability indicator
        this.ctx.fillStyle = `rgba(0, 255, 136, ${animation.probability})`;
        this.ctx.fillRect(
            currentX * cellSize + 2,
            currentY * cellSize + 2,
            cellSize - 4,
            cellSize - 4
        );
    }

    /**
     * Render gate effect
     */
    renderGate(animation, cellSize) {
        const elapsed = Date.now() - animation.startTime;
        const progress = Math.min(elapsed / animation.duration, 1);
        const scale = 1 + Math.sin(progress * Math.PI) * 0.3;
        
        const [x, y] = animation.position;
        const centerX = x * cellSize + cellSize / 2;
        const centerY = y * cellSize + cellSize / 2;
        
        const gateColors = {
            'h': COLORS.GATE_H,
            'x': COLORS.GATE_X,
            'z': COLORS.GATE_Z,
            'cnot': COLORS.GATE_CNOT
        };
        
        this.ctx.save();
        this.ctx.translate(centerX, centerY);
        this.ctx.scale(scale, scale);
        this.ctx.globalAlpha = 1 - progress;
        
        this.ctx.fillStyle = gateColors[animation.gateType] || '#ffffff';
        this.ctx.fillRect(-cellSize / 2, -cellSize / 2, cellSize, cellSize);
        
        this.ctx.restore();
    }

    /**
     * Render food particles
     */
    renderFoodParticles(animation, cellSize) {
        const currentTime = Date.now();
        const elapsed = currentTime - animation.startTime;
        const progress = Math.min(elapsed / animation.duration, 1);
        
        const [x, y] = animation.position;
        const centerX = x * cellSize + cellSize / 2;
        const centerY = y * cellSize + cellSize / 2;
        
        this.ctx.save();
        
        for (const particle of animation.particles) {
            particle.distance += particle.speed;
            particle.alpha = 1 - progress;
            
            const px = centerX + Math.cos(particle.angle) * particle.distance;
            const py = centerY + Math.sin(particle.angle) * particle.distance;
            
            this.ctx.globalAlpha = particle.alpha;
            this.ctx.fillStyle = COLORS.FOOD;
            this.ctx.beginPath();
            this.ctx.arc(px, py, particle.size, 0, Math.PI * 2);
            this.ctx.fill();
        }
        
        this.ctx.restore();
    }

    /**
     * Render all animations
     */
    render(cellSize) {
        const currentTime = Date.now();
        
        for (const animation of this.activeAnimations) {
            const elapsed = currentTime - animation.startTime;
            if (elapsed >= animation.duration) continue;
            
            switch (animation.type) {
                case 'glow':
                    this.renderGlow(animation, cellSize);
                    break;
                case 'superposition':
                    this.renderSuperposition(animation, cellSize);
                    break;
                case 'tunneling':
                    this.renderTunneling(animation, cellSize);
                    break;
                case 'gate':
                    this.renderGate(animation, cellSize);
                    break;
                case 'food_particles':
                    this.renderFoodParticles(animation, cellSize);
                    break;
            }
        }
    }

    /**
     * Clear all animations
     */
    clear() {
        this.activeAnimations = [];
    }
}

