"""
Quantum backend configuration for Quantum Snake Game
"""
import os

# Quantum Backend Configuration
QUANTUM_BACKEND = os.getenv('QUANTUM_BACKEND', 'qasm_simulator')  # 'qasm_simulator' or 'ibm_quantum'
IBM_QUANTUM_TOKEN = os.getenv('IBM_QUANTUM_TOKEN', '')

# Game Configuration
GRID_WIDTH = 20
GRID_HEIGHT = 20
INITIAL_SNAKE_LENGTH = 3

# Quantum Parameters
SUPERPOSITION_QUBITS = 4  # Number of qubits for position superposition
ENTANGLEMENT_QUBITS = 2   # Qubits for entangled food pairs
MEASUREMENT_SHOTS = 1024  # Number of measurement shots for probability estimation
TUNNELING_PROBABILITY_BASE = 0.3  # Base probability for quantum tunneling

# Gate Effects
H_GATE_SPLIT_PATHS = 2    # Number of paths H gate creates
X_GATE_DURATION = 5       # Frames X gate effect lasts
Z_GATE_DURATION = 10      # Frames Z gate invulnerability lasts
CNOT_LINK_DURATION = 15   # Frames CNOT gate link lasts

# AI Configuration
AI_SIMULATION_DEPTH = 3   # Depth of many-worlds simulation
AI_SIMULATION_BRANCHES = 5  # Number of parallel futures to simulate

