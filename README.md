# 🐍 Quantum Snake Game - Qiskit Edition

An advanced quantum computing demonstration game that integrates real quantum computation principles using Qiskit into the classic Snake game. This project showcases quantum superposition, entanglement, measurement collapse, quantum gates, tunneling, and probabilistic outcomes in an interactive gaming environment.

## 🧠 Quantum Concepts Implemented

### 1. Quantum Superposition
The snake head exists in multiple positions simultaneously until measurement. The quantum state is represented as:
```
|ψ⟩ = α|x₁,y₁⟩ + β|x₂,y₂⟩ + ...
```
- Snake position is encoded as a quantum state vector using Qiskit circuits
- Superposition is maintained until measurement is triggered
- Player can delay measurement to explore quantum uncertainty

### 2. Measurement & Collapse
Quantum measurement collapses the superposition to a single classical state:
- **Triggers**: Wall collision, eating food, player-triggered observation
- **Process**: Position chosen probabilistically based on quantum amplitudes
- **Visualization**: Collapse animations with screen shake effects

### 3. Entangled Quantum Food
Food spawns in entangled pairs using Bell states:
```
|ψ⟩ = (1/√2)(|eatA⟩|vanishB⟩ + |eatB⟩|vanishA⟩)
```
- Eating one food instantly affects its entangled partner
- Food exists in superposition until observed
- Demonstrates quantum non-locality

### 4. Quantum Gates as Power-Ups
Real quantum gates implemented via Qiskit circuits:

| Gate | Gameplay Effect |
|------|----------------|
| **H (Hadamard)** | Splits snake into multiple probable paths |
| **X (Pauli-X)** | Reverses snake direction |
| **Z (Pauli-Z)** | Phase shift → temporary invulnerability |
| **CNOT** | Links snake segments together |

Each gate executes actual Qiskit quantum circuits, not just visual effects.

### 5. Quantum Tunneling
Snake can probabilistically tunnel through walls:
- Probability: P(tunnel) = e^(-2αd) where d is wall thickness
- Failed tunneling triggers measurement and potential death
- Visualizes quantum barrier penetration

### 6. Many-Worlds Quantum AI
Enemy snake uses many-worlds interpretation:
- Simulates multiple parallel futures
- Chooses move with highest survival probability
- Uses probabilistic tree search across quantum branches

### 7. Quantum Score System
Score calculated as expectation value:
```
Score = ⟨ψ|S|ψ⟩
```
- Higher superposition entropy = higher expected score
- Final score reflects quantum uncertainty
- Demonstrates quantum measurement statistics

## 🛠️ Technology Stack

### Backend
- **Python 3.10+**
- **Qiskit**: Quantum circuit creation and execution
- **Qiskit Aer**: Quantum simulator backend
- **Flask**: REST API server
- **NumPy**: Numerical computations

### Frontend
- **HTML5 + CSS3**: Modern UI with quantum-themed animations
- **JavaScript (ES6+)**: Game logic and API communication
- **Canvas API**: Grid-based rendering with quantum visualizations

## 📁 Project Structure

```
quantum-snake/
├── backend/
│   ├── app.py                    # Flask API server
│   ├── quantum_engine.py         # Core quantum logic
│   ├── quantum_snake.py          # Quantum snake state model
│   ├── quantum_food.py           # Entangled food system
│   ├── quantum_gates.py          # Gate-based powerups
│   ├── quantum_measurement.py    # Measurement + collapse logic
│   ├── quantum_ai.py             # Many-worlds enemy snake AI
│   └── config.py                 # Quantum backend configs
├── frontend/
│   ├── index.html
│   ├── style.css
│   ├── game.js                   # Main game loop
│   ├── renderer.js               # Canvas rendering
│   ├── quantum_api.js            # Backend communication
│   └── animations.js             # Transitions & effects
├── shared/
│   ├── constants.js
│   └── probability.js
├── README.md
└── requirements.txt
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.10 or higher
- Node.js (for serving frontend, or use any HTTP server)
- pip (Python package manager)

### Backend Setup

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. (Optional) Configure IBM Quantum backend:
   - Set `IBM_QUANTUM_TOKEN` environment variable
   - Modify `QUANTUM_BACKEND` in `backend/config.py`

3. Start the Flask server:
```bash
cd backend
python app.py
```

The API server will run on `http://localhost:5000`

### Frontend Setup

1. Serve the frontend files using any HTTP server:

**Option 1: Python HTTP Server**
```bash
cd frontend
python -m http.server 8000
```

**Option 2: Node.js http-server**
```bash
npx http-server frontend -p 8000
```

2. Open browser and navigate to:
```
http://localhost:8000
```

## 🎮 Gameplay

### Controls
- **Arrow Keys**: Move snake (creates superposition)
- **Space**: Manually trigger measurement/collapse
- **R**: Reset game

### Game Mechanics

1. **Moving**: Each move creates quantum superposition - snake head exists in multiple positions
2. **Measurement**: Automatically triggered on:
   - Wall collision
   - Eating food
   - Manual trigger (Space key)
3. **Food**: Entangled pairs - eating one may cause the other to vanish
4. **Gates**: Collect quantum gate power-ups for special effects
5. **Score**: Based on quantum expectation value - higher entropy = higher potential score

## 🔬 Why Qiskit?

This game uses **real quantum computation**, not simulated randomness:

1. **Authentic Quantum Circuits**: All quantum states are represented as actual Qiskit quantum circuits
2. **Real Measurement**: Probabilities come from quantum circuit execution, not PRNG
3. **Academic Validity**: Demonstrates genuine quantum computing principles
4. **Extensible**: Can connect to real IBM Quantum hardware (with API token)

## 🎨 Visual Features

- **Superposition Visualization**: Multiple semi-transparent snake heads showing probability distribution
- **Entanglement Effects**: Glowing food pairs with probability indicators
- **Collapse Animations**: Screen shake and visual feedback on measurement
- **Quantum Glow**: Probability-based glow effects for uncertain states
- **Gate Effects**: Animated power-up collection with gate-specific colors

## 📊 API Endpoints

### `POST /quantum/move`
Move snake in quantum superposition
- Body: `{"direction": [dx, dy]}`
- Returns: Position, superposition state, entropy

### `POST /quantum/measure`
Trigger measurement/collapse
- Body: `{"trigger": "player_triggered"}`
- Returns: Collapsed position

### `GET /quantum/food`
Get all food positions and probabilities

### `POST /quantum/food`
Attempt to eat food
- Body: `{"position": [x, y]}`
- Returns: Success status, score update

### `GET /quantum/gate`
Get all gate positions

### `POST /quantum/gate`
Collect gate at position
- Body: `{"position": [x, y]}`
- Returns: Gate type, effect description

### `POST /quantum/ai`
Update AI snake using many-worlds simulation

### `GET /quantum/score`
Calculate quantum score as expectation value

### `GET /quantum/state`
Get complete game state

### `POST /quantum/reset`
Reset game to initial state

## 🔬 Academic Applications

This project demonstrates:
- Quantum state representation and manipulation
- Measurement and wavefunction collapse
- Quantum entanglement (Bell states)
- Quantum gates and their effects
- Quantum tunneling probability
- Many-worlds interpretation
- Expectation value calculations

Suitable for:
- Quantum computing education
- Research demonstrations
- Interactive quantum mechanics visualization
- Game-based learning

## 🐛 Troubleshooting

### Backend won't start
- Ensure Python 3.10+ is installed
- Check all dependencies are installed: `pip install -r requirements.txt`
- Verify port 5000 is not in use

### Frontend can't connect
- Ensure backend is running on `http://localhost:5000`
- Check browser console for CORS errors
- Verify API_BASE_URL in `frontend/shared/constants.js`

### Quantum circuits not working
- Verify Qiskit installation: `python -c "import qiskit; print(qiskit.__version__)"`
- Check Qiskit Aer backend is available
- Review quantum_engine.py for circuit creation

## 📝 License

This project is provided as an educational demonstration of quantum computing principles.

## 🙏 Acknowledgments

- Qiskit team for the quantum computing framework
- IBM Quantum for quantum hardware access (optional)
- Quantum computing community for inspiration

---

**Built with real quantum computation using Qiskit** ⚛️

