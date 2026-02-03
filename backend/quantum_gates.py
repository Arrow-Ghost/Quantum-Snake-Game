"""
Quantum Gates as Power-Ups - Enhanced with Strategic Gameplay
Implements real quantum gates via Qiskit with meaningful, challenging effects
"""
from qiskit import QuantumCircuit
from typing import Dict, List, Tuple, Optional
import numpy as np
from quantum_engine import QuantumEngine
import config


class QuantumGate:
    """
    Quantum gate power-up with strategic gameplay effects
    Each gate has meaningful quantum mechanics and strategic value
    """
    
    def __init__(self, gate_type: str, position: Tuple[int, int], difficulty: int = 1):
        self.gate_type = gate_type.lower()  # 'h', 'x', 'z', 'cnot', 'y', 's', 't'
        self.position = position
        self.collected = False
        self.engine = QuantumEngine()
        self.difficulty = difficulty
        self.charge_time = 0  # Time until gate can be used
        self.uses_remaining = self._get_max_uses()
    
    def _get_max_uses(self) -> int:
        """Get maximum uses based on gate type and difficulty"""
        # Higher difficulty = more strategic gates
        base_uses = {
            'h': 3,      # Hadamard - versatile
            'x': 2,      # X gate - powerful but risky
            'z': 1,      # Z gate - defensive
            'cnot': 2,   # CNOT - strategic
            'y': 2,      # Y gate - rotation
            's': 1,      # S gate - phase
            't': 1       # T gate - phase
        }
        return base_uses.get(self.gate_type, 1) + (self.difficulty - 1)
    
    def apply_to_snake(self, snake) -> Dict[str, any]:
        """
        Apply gate effect to snake with real quantum mechanics
        
        Args:
            snake: QuantumSnake instance to affect
            
        Returns:
            Dictionary with effect details and result
        """
        if self.uses_remaining <= 0:
            return {'success': False, 'message': 'Gate exhausted'}
        
        # Use snake's apply_gate method which handles quantum circuits properly
        gate_result = snake.apply_gate(self.gate_type)
        
        result = {
            'success': True,
            'gate_type': self.gate_type,
            'effect': {},
            'quantum_state_changed': True,
            'message': gate_result.get('message', 'Gate applied')
        }
        
        if self.gate_type == 'h':
            result['effect'] = {
                'type': 'superposition_boost',
                'entropy_increase': 1.5,
                'duration': 10
            }
            result['message'] = 'Superposition amplified! Snake exists in multiple states.'
            
        elif self.gate_type == 'x':
            result['effect'] = {
                'type': 'direction_flip',
                'quantum_flip': True
            }
            result['message'] = 'Quantum flip! Direction reversed and state inverted.'
            
        elif self.gate_type == 'z':
            duration = 8 + (self.difficulty * 2)
            result['effect'] = {
                'type': 'phase_shift',
                'invulnerability': True,
                'duration': duration
            }
            result['message'] = f'Phase shift active! Invulnerable for {duration} moves.'
            
        elif self.gate_type == 'cnot':
            duration = 12 + (self.difficulty * 3)
            result['effect'] = {
                'type': 'entanglement',
                'body_link': True,
                'duration': duration
            }
            result['message'] = 'Entanglement activated! Body segments linked quantumly.'
            
        elif self.gate_type == 'y':
            result['effect'] = {
                'type': 'quantum_teleport',
                'teleport': True
            }
            result['message'] = 'Quantum teleportation! Position shifted.'
            
        elif self.gate_type == 's':
            result['effect'] = {
                'type': 'time_dilation',
                'speed_reduction': 0.5,
                'duration': 6
            }
            result['message'] = 'Time dilation! Moves are slower but more precise.'
            
        elif self.gate_type == 't':
            result['effect'] = {
                'type': 'entropy_boost',
                'entropy_multiplier': 1.5,
                'duration': 8
            }
            result['message'] = 'Quantum phase boost! Higher superposition entropy.'
        
        self.uses_remaining -= 1
        return result
    
    def get_description(self) -> str:
        """Get detailed description of gate effect"""
        descriptions = {
            'h': 'Hadamard Gate: Amplifies superposition, allowing snake to exist in multiple positions simultaneously. Increases quantum entropy.',
            'x': 'Pauli-X Gate: Quantum bit flip. Reverses snake direction and inverts quantum state. Strategic escape mechanism.',
            'z': 'Pauli-Z Gate: Phase shift creates quantum invulnerability. Snake can phase through obstacles temporarily.',
            'cnot': 'CNOT Gate: Creates quantum entanglement between head and body. Body segments follow head quantum state.',
            'y': 'Pauli-Y Gate: Complex quantum rotation. Teleports snake to a quantum superposition of positions.',
            's': 'S Gate: Phase gate that dilates time. Reduces movement speed but increases precision.',
            't': 'T Gate: π/8 phase gate. Increases quantum entropy and superposition potential for higher scores.'
        }
        return descriptions.get(self.gate_type, 'Unknown quantum gate')
    
    def get_color(self) -> str:
        """Get color for visualization"""
        colors = {
            'h': '#00ff00',    # Green - superposition
            'x': '#ff0000',    # Red - flip
            'z': '#0000ff',    # Blue - phase
            'cnot': '#ff00ff', # Magenta - entanglement
            'y': '#ffff00',    # Yellow - rotation
            's': '#00ffff',    # Cyan - phase
            't': '#ff8800'     # Orange - entropy
        }
        return colors.get(self.gate_type, '#ffffff')
    
    def get_symbol(self) -> str:
        """Get quantum gate symbol"""
        symbols = {
            'h': 'H',
            'x': 'X',
            'z': 'Z',
            'cnot': '⊕',
            'y': 'Y',
            's': 'S',
            't': 'T'
        }
        return symbols.get(self.gate_type, '?')
    
    def get_difficulty_color(self) -> str:
        """Get color based on difficulty"""
        if self.difficulty >= 3:
            return '#ff0000'  # Hard
        elif self.difficulty >= 2:
            return '#ffaa00'  # Medium
        return '#00ff00'  # Easy


class QuantumGateManager:
    """
    Manages quantum gate power-ups with difficulty scaling
    """
    
    def __init__(self, grid_width: int = config.GRID_WIDTH, grid_height: int = config.GRID_HEIGHT):
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.active_gates: List[QuantumGate] = []
        self.gate_types = ['h', 'x', 'z', 'cnot', 'y', 's', 't']
        self.difficulty_level = 1
        self.gates_collected = 0
        self.spawn_timer = 0
        self.spawn_interval = 15  # Spawn gate every 15 moves
    
    def set_difficulty(self, level: int):
        """Set difficulty level (1-5)"""
        self.difficulty_level = max(1, min(5, level))
        self.spawn_interval = max(8, 20 - (level * 2))
    
    def spawn_gate(self, exclude_positions: List[Tuple[int, int]] = None, 
                   force_type: Optional[str] = None) -> Optional[QuantumGate]:
        """
        Spawn a quantum gate with difficulty-based selection
        
        Args:
            exclude_positions: Positions to avoid
            force_type: Force specific gate type (for testing)
            
        Returns:
            New QuantumGate instance or None
        """
        import random
        
        exclude_positions = exclude_positions or []
        
        # Find available position
        available_positions = [
            (x, y) 
            for x in range(self.grid_width) 
            for y in range(self.grid_height)
            if (x, y) not in exclude_positions
        ]
        
        if not available_positions:
            return None
        
        position = random.choice(available_positions)
        
        # Select gate type based on difficulty
        if force_type:
            gate_type = force_type
        else:
            gate_type = self._select_gate_by_difficulty()
        
        # Calculate gate difficulty (1-5)
        gate_difficulty = self._calculate_gate_difficulty(gate_type)
        
        gate = QuantumGate(gate_type, position, gate_difficulty)
        self.active_gates.append(gate)
        
        return gate
    
    def _select_gate_by_difficulty(self) -> str:
        """Select gate type based on current difficulty"""
        import random
        
        # Easy gates (always available)
        easy_gates = ['h', 'x']
        
        # Medium gates (difficulty 2+)
        medium_gates = ['z', 'cnot']
        
        # Hard gates (difficulty 3+)
        hard_gates = ['y', 's', 't']
        
        if self.difficulty_level >= 3:
            # Can spawn any gate
            return random.choice(self.gate_types)
        elif self.difficulty_level >= 2:
            # Easy and medium gates
            return random.choice(easy_gates + medium_gates)
        else:
            # Only easy gates
            return random.choice(easy_gates)
    
    def _calculate_gate_difficulty(self, gate_type: str) -> int:
        """Calculate difficulty level for a gate"""
        # Base difficulty based on gate complexity
        base_difficulty = {
            'h': 1,
            'x': 2,
            'z': 2,
            'cnot': 3,
            'y': 3,
            's': 2,
            't': 3
        }
        
        base = base_difficulty.get(gate_type, 1)
        # Scale with game difficulty
        return min(5, base + (self.difficulty_level - 1))
    
    def check_gate_collision(self, position: Tuple[int, int]) -> Optional[QuantumGate]:
        """Check if position collides with any gate"""
        for gate in self.active_gates:
            if not gate.collected and gate.position == position:
                return gate
        return None
    
    def collect_gate(self, position: Tuple[int, int]) -> Optional[QuantumGate]:
        """Collect gate at position"""
        gate = self.check_gate_collision(position)
        if gate:
            gate.collected = True
            self.gates_collected += 1
            return gate
        return None
    
    def remove_collected_gates(self) -> None:
        """Remove collected gates from active list"""
        self.active_gates = [gate for gate in self.active_gates if not gate.collected]
    
    def get_active_gate_positions(self) -> List[Tuple[int, int]]:
        """Get positions of all active gates"""
        return [gate.position for gate in self.active_gates if not gate.collected]
    
    def update_spawn_timer(self):
        """Update spawn timer and spawn gates if needed"""
        self.spawn_timer += 1
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_timer = 0
            return True
        return False
