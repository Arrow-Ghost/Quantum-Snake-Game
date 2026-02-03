"""
Entangled Quantum Food System
Food spawns in entangled pairs using Bell states
Eating one food instantly affects the other
"""
from qiskit import QuantumCircuit
from typing import List, Tuple, Dict, Optional
import numpy as np
from quantum_engine import QuantumEngine
import config


class EntangledFood:
    """
    Entangled food pair in Bell state
    |ψ⟩ = (1/√2)(|eatA⟩|vanishB⟩ + |eatB⟩|vanishA⟩)
    """
    
    def __init__(self, food_id: int, position_a: Tuple[int, int], position_b: Tuple[int, int]):
        self.food_id = food_id
        self.engine = QuantumEngine()
        
        # Entangled pair positions
        self.position_a = position_a
        self.position_b = position_b
        
        # Quantum state
        self.entanglement_circuit = self.engine.create_bell_state()
        self.is_measured = False
        self.measured_state: Optional[str] = None
        
        # Food state: 'exists', 'eaten_a', 'eaten_b', 'both_eaten'
        self.state = 'exists'
    
    def measure_entanglement(self) -> str:
        """
        Measure entangled state to determine which food was eaten
        
        Returns:
            'a' if food A was eaten, 'b' if food B was eaten
        """
        if self.is_measured:
            return self.measured_state
        
        # Collapse Bell state
        result = self.engine.collapse_state(self.entanglement_circuit)
        self.measured_state = result
        self.is_measured = True
        
        # Interpret measurement: '00' or '11' from Bell state
        if result == '00' or result == '0':
            return 'a'
        elif result == '11' or result == '1':
            return 'b'
        else:
            # Default based on first bit
            return 'a' if result[0] == '0' else 'b'
    
    def eat(self, position: Tuple[int, int]) -> bool:
        """
        Attempt to eat food at given position
        Triggers entanglement collapse
        
        Args:
            position: Position where snake tried to eat
            
        Returns:
            True if food was successfully eaten
        """
        if self.state != 'exists':
            return False
        
        # Check if position matches either entangled food
        if position == self.position_a:
            # Measure entanglement
            result = self.measure_entanglement()
            
            if result == 'a':
                self.state = 'eaten_a'
                return True
            else:
                # Entanglement: eating A causes B to vanish
                self.state = 'eaten_b'
                return False
        
        elif position == self.position_b:
            result = self.measure_entanglement()
            
            if result == 'b':
                self.state = 'eaten_b'
                return True
            else:
                # Entanglement: eating B causes A to vanish
                self.state = 'eaten_a'
                return False
        
        return False
    
    def get_active_positions(self) -> List[Tuple[int, int]]:
        """
        Get positions where food currently exists (not yet collapsed)
        
        Returns:
            List of active food positions
        """
        if self.state == 'exists' and not self.is_measured:
            # Both exist in superposition
            return [self.position_a, self.position_b]
        elif self.state == 'eaten_a':
            return []
        elif self.state == 'eaten_b':
            return []
        elif self.state == 'exists' and self.is_measured:
            # After measurement, only one exists
            if self.measured_state and (self.measured_state[0] == '0' or self.measured_state == '0'):
                return [self.position_a]
            else:
                return [self.position_b]
        
        return []
    
    def get_visualization_probability(self) -> Dict[Tuple[int, int], float]:
        """
        Get probability of food existing at each position
        For visualization before measurement
        
        Returns:
            Dictionary mapping positions to existence probabilities
        """
        if self.is_measured:
            if self.state == 'eaten_a' or self.state == 'eaten_b':
                return {}
            elif self.measured_state:
                if self.measured_state[0] == '0' or self.measured_state == '0':
                    return {self.position_a: 1.0}
                else:
                    return {self.position_b: 1.0}
        
        # Before measurement: equal probability at both positions
        return {
            self.position_a: 0.5,
            self.position_b: 0.5
        }


class QuantumFoodManager:
    """
    Manages all entangled food pairs in the game
    """
    
    def __init__(self, grid_width: int = config.GRID_WIDTH, grid_height: int = config.GRID_HEIGHT):
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.food_pairs: List[EntangledFood] = []
        self.next_food_id = 0
    
    def spawn_entangled_pair(self, exclude_positions: List[Tuple[int, int]] = None) -> EntangledFood:
        """
        Spawn a new entangled food pair at random positions
        
        Args:
            exclude_positions: Positions to avoid when spawning
            
        Returns:
            New EntangledFood pair
        """
        exclude_positions = exclude_positions or []
        
        # Find two random positions
        available_positions = [
            (x, y) 
            for x in range(self.grid_width) 
            for y in range(self.grid_height)
            if (x, y) not in exclude_positions
        ]
        
        if len(available_positions) < 2:
            # Fallback: use any positions
            available_positions = [
                (x, y) 
                for x in range(self.grid_width) 
                for y in range(self.grid_height)
            ]
        
        # Select two distinct positions
        indices = np.random.choice(len(available_positions), size=2, replace=False)
        pos_a = available_positions[indices[0]]
        pos_b = available_positions[indices[1]]
        
        food_pair = EntangledFood(self.next_food_id, pos_a, pos_b)
        self.food_pairs.append(food_pair)
        self.next_food_id += 1
        
        return food_pair
    
    def check_food_collision(self, position: Tuple[int, int]) -> Optional[EntangledFood]:
        """
        Check if position collides with any food
        
        Args:
            position: Position to check
            
        Returns:
            EntangledFood if collision, None otherwise
        """
        for food_pair in self.food_pairs:
            active_positions = food_pair.get_active_positions()
            if position in active_positions:
                return food_pair
        
        return None
    
    def eat_food(self, position: Tuple[int, int]) -> bool:
        """
        Attempt to eat food at position
        
        Args:
            position: Position where snake tried to eat
            
        Returns:
            True if food was successfully eaten
        """
        food_pair = self.check_food_collision(position)
        if food_pair:
            return food_pair.eat(position)
        return False
    
    def remove_eaten_food(self) -> None:
        """Remove food pairs that have been eaten"""
        self.food_pairs = [
            food for food in self.food_pairs 
            if food.state == 'exists'
        ]
    
    def get_all_food_positions(self) -> List[Tuple[int, int]]:
        """
        Get all active food positions for rendering
        
        Returns:
            List of all food positions
        """
        positions = []
        for food_pair in self.food_pairs:
            positions.extend(food_pair.get_active_positions())
        return positions
    
    def get_food_probabilities(self) -> Dict[Tuple[int, int], float]:
        """
        Get probability map of all food positions
        
        Returns:
            Dictionary mapping positions to existence probabilities
        """
        probabilities = {}
        for food_pair in self.food_pairs:
            food_probs = food_pair.get_visualization_probability()
            for pos, prob in food_probs.items():
                if pos in probabilities:
                    probabilities[pos] = max(probabilities[pos], prob)
                else:
                    probabilities[pos] = prob
        
        return probabilities

