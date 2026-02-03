/**
 * API communication with quantum backend
 */

class QuantumAPI {
    constructor(baseURL = API_BASE_URL) {
        this.baseURL = baseURL;
    }

    async move(direction) {
        try {
            const response = await fetch(`${this.baseURL}/quantum/move`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ direction })
            });
            return await response.json();
        } catch (error) {
            console.error('Move error:', error);
            return { success: false, error: error.message };
        }
    }

    async measure(trigger = 'player_triggered') {
        try {
            const response = await fetch(`${this.baseURL}/quantum/measure`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ trigger })
            });
            return await response.json();
        } catch (error) {
            console.error('Measure error:', error);
            return { success: false, error: error.message };
        }
    }

    async getFood() {
        try {
            const response = await fetch(`${this.baseURL}/quantum/food`);
            return await response.json();
        } catch (error) {
            console.error('Get food error:', error);
            return { success: false, error: error.message };
        }
    }

    async eatFood(position) {
        try {
            const response = await fetch(`${this.baseURL}/quantum/food`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ position })
            });
            return await response.json();
        } catch (error) {
            console.error('Eat food error:', error);
            return { success: false, error: error.message };
        }
    }

    async getGates() {
        try {
            const response = await fetch(`${this.baseURL}/quantum/gate`);
            return await response.json();
        } catch (error) {
            console.error('Get gates error:', error);
            return { success: false, error: error.message };
        }
    }

    async collectGate(position) {
        try {
            const response = await fetch(`${this.baseURL}/quantum/gate`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ position })
            });
            return await response.json();
        } catch (error) {
            console.error('Collect gate error:', error);
            return { success: false, error: error.message };
        }
    }

    async updateAI() {
        try {
            const response = await fetch(`${this.baseURL}/quantum/ai`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ update: true })
            });
            return await response.json();
        } catch (error) {
            console.error('Update AI error:', error);
            return { success: false, error: error.message };
        }
    }

    async getScore() {
        try {
            const response = await fetch(`${this.baseURL}/quantum/score`);
            return await response.json();
        } catch (error) {
            console.error('Get score error:', error);
            return { success: false, error: error.message };
        }
    }

    async getGameState() {
        try {
            const response = await fetch(`${this.baseURL}/quantum/state`);
            return await response.json();
        } catch (error) {
            console.error('Get game state error:', error);
            return { success: false, error: error.message };
        }
    }

    async resetGame(difficulty = 1) {
        try {
            const response = await fetch(`${this.baseURL}/quantum/reset`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ difficulty })
            });
            return await response.json();
        } catch (error) {
            console.error('Reset game error:', error);
            return { success: false, error: error.message };
        }
    }
}

// Global API instance
const quantumAPI = new QuantumAPI();

