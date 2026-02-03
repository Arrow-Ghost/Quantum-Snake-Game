/**
 * Game constants and configuration
 */

const GRID_WIDTH = 20;
const GRID_HEIGHT = 20;
const CELL_SIZE = 25;
const CANVAS_WIDTH = GRID_WIDTH * CELL_SIZE;
const CANVAS_HEIGHT = GRID_HEIGHT * CELL_SIZE;

const COLORS = {
    SNAKE: '#00ff88',
    SNAKE_SUPERPOSITION: '#00ccff',
    FOOD: '#ff4444',
    FOOD_ENTANGLED: '#ff8844',
    GATE_H: '#00ff00',
    GATE_X: '#ff0000',
    GATE_Z: '#0000ff',
    GATE_CNOT: '#ff00ff',
    BACKGROUND: '#0a0a0a',
    GRID: '#1a1a1a',
    AI_SNAKE: '#ff0088',
    TEXT: '#e0e0e0'
};

const DIRECTIONS = {
    UP: [0, -1],
    DOWN: [0, 1],
    LEFT: [-1, 0],
    RIGHT: [1, 0]
};

const KEY_CODES = {
    ARROW_UP: 'ArrowUp',
    ARROW_DOWN: 'ArrowDown',
    ARROW_LEFT: 'ArrowLeft',
    ARROW_RIGHT: 'ArrowRight',
    SPACE: ' ',
    R: 'r'
};

const API_BASE_URL = 'http://localhost:3000';

const GAME_SPEED = 120; // milliseconds per frame (faster, more responsive)
const MIN_MOVE_INTERVAL = 80; // Minimum time between moves for responsiveness

const QUANTUM_EFFECTS = {
    GLOW_INTENSITY: 0.5,
    SUPERPOSITION_OPACITY: 0.6,
    TUNNELING_PROBABILITY_DISPLAY: true
};

