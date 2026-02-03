"""
Quantum Snake state model with superposition
Snake head exists in multiple positions simultaneously until measurement
"""
from qiskit import QuantumCircuit
from typing import List, Tuple, Dict, Optional
import numpy as np
from quantum_engine import QuantumEngine
import config


class QuantumSnake:
    """
    Quantum snake that exists in superposition of positions
    |ψ⟩ = α|x₁,y₁⟩ + β|x₂,y₂⟩ + ...
    """
    
    def __init__(self, start_x: int, start_y: int, length: int = config.INITIAL_SNAKE_LENGTH):
        self.engine = QuantumEngine()
        self.grid_width = config.GRID_WIDTH
        self.grid_height = config.GRID_HEIGHT
        
        # Classical snake body (always measured/realized)
        self.body: List[Tuple[int, int]] = [(start_x, start_y - i) for i in range(length)]
        
        # Quantum head position (in superposition)
        self.head_circuit: Optional[QuantumCircuit] = None
        self.head_superposition: Dict[Tuple[int, int], float] = {}
        self.is_measured = True
        self.current_head: Tuple[int, int] = (start_x, start_y)
        
        # Quantum state properties
        self.entanglement_partners: List[int] = []  # IDs of entangled snakes
        self.active_gates: Dict[str, int] = {}  # Active gate effects and durations
        
        # Initialize quantum head
        self._initialize_quantum_head()
    
    def _initialize_quantum_head(self):
        """Initialize quantum head in superposition"""
        self.head_circuit = self.engine.create_position_circuit()
        self.is_measured = False
        self._update_superposition()
    
    def _update_superposition(self):
        """
        Update superposition probabilities from quantum circuit
        Calculates probability distribution over possible positions
        """
        if not self.head_circuit:
            return
        
        probs = self.engine.get_probability_distribution(self.head_circuit)
        self.head_superposition = {}
        
        for binary_state, probability in probs.items():
            try:
                x, y = self.engine.decode_position(
                    binary_state, 
                    self.grid_width, 
                    self.grid_height
                )
                self.head_superposition[(x, y)] = probability
            except:
                continue
        
        # Normalize probabilities
        total = sum(self.head_superposition.values())
        if total > 0:
            self.head_superposition = {
                pos: prob / total 
                for pos, prob in self.head_superposition.items()
            }
    
    def move(self, direction: Tuple[int, int]) -> None:
        """
        Move snake in given direction, creating superposition
        
        Args:
            direction: (dx, dy) movement vector
        """
        if self.is_measured:
            # Classical move - wrap around grid edges
            new_head = (
                (self.current_head[0] + direction[0]) % self.grid_width,
                (self.current_head[1] + direction[1]) % self.grid_height
            )
            
            # Check collision before moving
            if self.check_collision(new_head):
                # Collision detected - don't move
                return
            
            self.current_head = new_head
            self.body.insert(0, self.current_head)
            self.body.pop()
            
            # Reinitialize quantum head for next move
            self._initialize_quantum_head()
        else:
            # Quantum move: create superposition of possible positions
            new_superposition = {}
            
            for (x, y), prob in self.head_superposition.items():
                new_x = (x + direction[0]) % self.grid_width
                new_y = (y + direction[1]) % self.grid_height
                new_pos = (new_x, new_y)
                
                # Filter out invalid positions (collisions)
                if not self.check_collision(new_pos):
                    if new_pos in new_superposition:
                        new_superposition[new_pos] += prob
                    else:
                        new_superposition[new_pos] = prob
            
            # If all positions are invalid, collapse to current position
            if len(new_superposition) == 0:
                self.is_measured = True
                # Keep current position
            else:
                self.head_superposition = new_superposition
                # Update circuit to reflect new superposition
                self._rebuild_circuit_from_superposition()
    
    def _rebuild_circuit_from_superposition(self):
        """Rebuild quantum circuit from current superposition probabilities"""
        # Create new circuit
        self.head_circuit = self.engine.create_position_circuit()
        
        # Apply rotations to match desired probabilities
        # This is a simplified approach - in practice, would use more sophisticated state preparation
        if len(self.head_superposition) > 0:
            # Normalize and encode probabilities into circuit
            # For now, maintain superposition structure
            pass
    
    def measure(self) -> Tuple[int, int]:
        """
        Measure/collapse quantum state to single position
        
        Returns:
            Collapsed head position (x, y)
        """
        if self.is_measured:
            return self.current_head
        
        # Collapse based on probability distribution
        if not self.head_superposition:
            self._update_superposition()
        
        # Sample from probability distribution
        positions = list(self.head_superposition.keys())
        probabilities = list(self.head_superposition.values())
        
        collapsed_pos = np.random.choice(
            len(positions),
            p=probabilities
        )
        
        self.current_head = positions[collapsed_pos]
        self.is_measured = True
        
        # Update body
        if self.body:
            self.body[0] = self.current_head
        
        # Clear superposition
        self.head_superposition = {}
        self.head_circuit = None
        
        return self.current_head
    
    def apply_gate(self, gate_type: str) -> Dict[str, any]:
        """
        Apply quantum gate effect to snake
        
        Args:
            gate_type: Type of gate ('h', 'x', 'z', 'cnot', 'y', 's', 't')
            
        Returns:
            Dictionary with effect details
        """
        result = {'gate_type': gate_type, 'effect_applied': True}
        
        if gate_type == 'h':
            # Hadamard: Amplifies superposition
            if self.head_circuit:
                self.engine.apply_gate(self.head_circuit, 'h', [0, 1])
                self._update_superposition()
            self.active_gates['h'] = 10
            result['message'] = 'Superposition amplified!'
        
        elif gate_type == 'x':
            # X gate: Reverse direction and flip quantum state
            if self.head_circuit:
                self.engine.apply_gate(self.head_circuit, 'x', [0])
                self._update_superposition()
            self.body.reverse()
            self.active_gates['x'] = 5
            result['message'] = 'Quantum flip! Direction reversed.'
        
        elif gate_type == 'z':
            # Z gate: Phase shift (invulnerability)
            if self.head_circuit:
                self.engine.apply_gate(self.head_circuit, 'z', [0])
                self._update_superposition()
            self.active_gates['z'] = 8
            result['message'] = 'Phase shift active! Invulnerable.'
        
        elif gate_type == 'cnot':
            # CNOT: Entangles head and body
            if self.head_circuit and len(self.body) > 1:
                self.engine.apply_gate(self.head_circuit, 'cnot', [0], [1])
                self._update_superposition()
            self.active_gates['cnot'] = 12
            result['message'] = 'Entanglement activated!'
        
        elif gate_type == 'y':
            # Y gate: Complex rotation (teleport effect)
            if self.head_circuit:
                self.engine.apply_gate(self.head_circuit, 'y', [0, 1])
                self._update_superposition()
            self.active_gates['y'] = 1
            result['message'] = 'Quantum teleportation!'
        
        elif gate_type == 's':
            # S gate: Time dilation
            if self.head_circuit:
                self._update_superposition()
            self.active_gates['s'] = 6
            result['message'] = 'Time dilation active!'
        
        elif gate_type == 't':
            # T gate: Entropy boost
            if self.head_circuit:
                self._update_superposition()
            self.active_gates['t'] = 8
            result['message'] = 'Quantum phase boost!'
        
        return result
    
    def check_collision(self, position: Optional[Tuple[int, int]] = None) -> bool:
        """
        Check if snake collides with walls or itself
        
        Args:
            position: Position to check (default: current head)
            
        Returns:
            True if collision detected
        """
        check_pos = position or self.current_head
        
        # Note: We allow wrapping, so no wall collision check
        # Only check self-collision
        
        # Self collision (check body, not head)
        if check_pos in self.body[1:]:
            return True
        
        return False
    
    def grow(self) -> None:
        """Grow snake by one segment"""
        if self.body:
            self.body.append(self.body[-1])
    
    def get_quantum_entropy(self) -> float:
        """
        Calculate quantum entropy (measure of superposition)
        Higher entropy = more uncertainty
        
        Returns:
            Entropy value (0 = measured, >0 = superposition)
        """
        if self.is_measured or not self.head_superposition:
            return 0.0
        
        # Calculate Shannon entropy
        entropy = 0.0
        for prob in self.head_superposition.values():
            if prob > 0:
                entropy -= prob * np.log2(prob)
        
        return entropy
    
    def get_expected_position(self) -> Tuple[float, float]:
        """
        Calculate expected position from superposition
        
        Returns:
            Expected (x, y) position
        """
        if self.is_measured:
            return (float(self.current_head[0]), float(self.current_head[1]))
        
        if not self.head_superposition:
            return (float(self.current_head[0]), float(self.current_head[1]))
        
        exp_x = sum(x * prob for (x, y), prob in self.head_superposition.items())
        exp_y = sum(y * prob for (x, y), prob in self.head_superposition.items())
        
        return (exp_x, exp_y)
    
    def update_gate_effects(self) -> None:
        """Update active gate effect durations"""
        expired = []
        for gate, duration in self.active_gates.items():
            self.active_gates[gate] = duration - 1
            if self.active_gates[gate] <= 0:
                expired.append(gate)
        
        for gate in expired:
            del self.active_gates[gate]

