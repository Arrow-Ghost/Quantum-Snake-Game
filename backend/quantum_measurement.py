"""
Quantum Measurement and Collapse System
Handles measurement triggers and state collapse
"""
from typing import List, Tuple, Dict, Optional
from quantum_snake import QuantumSnake
from quantum_food import QuantumFoodManager
import numpy as np
import config


class MeasurementTrigger:
    """
    Defines when and how quantum measurement occurs
    """
    WALL_COLLISION = 'wall_collision'
    FOOD_EATEN = 'food_eaten'
    PLAYER_TRIGGERED = 'player_triggered'
    TUNNELING_FAILED = 'tunneling_failed'


class QuantumMeasurement:
    """
    Handles quantum measurement and state collapse
    """
    
    def __init__(self):
        self.measurement_history: List[Dict] = []
    
    def measure_snake(self, snake: QuantumSnake, trigger: str) -> Tuple[int, int]:
        """
        Measure snake position and collapse superposition
        
        Args:
            snake: QuantumSnake to measure
            trigger: Reason for measurement
            
        Returns:
            Collapsed position (x, y)
        """
        collapsed_pos = snake.measure()
        
        # Record measurement
        self.measurement_history.append({
            'trigger': trigger,
            'position': collapsed_pos,
            'entropy_before': snake.get_quantum_entropy(),
            'timestamp': len(self.measurement_history)
        })
        
        return collapsed_pos
    
    def check_measurement_required(self, snake: QuantumSnake, 
                                   new_position: Optional[Tuple[int, int]] = None) -> bool:
        """
        Check if measurement is required based on game state
        
        Args:
            snake: QuantumSnake to check
            new_position: Proposed new position
            
        Returns:
            True if measurement should occur
        """
        # Always measure if snake is already measured
        if snake.is_measured:
            return False
        
        # Check wall collision
        if new_position:
            if snake.check_collision(new_position):
                return True
        
        return False
    
    def attempt_tunneling(self, snake: QuantumSnake, 
                         wall_position: Tuple[int, int],
                         wall_thickness: int = 1) -> Tuple[bool, Optional[Tuple[int, int]]]:
        """
        Attempt quantum tunneling through wall
        
        Args:
            snake: QuantumSnake attempting tunnel
            wall_position: Position of wall
            wall_thickness: Thickness of wall (affects probability)
            
        Returns:
            Tuple (success, new_position)
        """
        # Calculate tunneling probability
        # P(tunnel) = e^(-2αd) where d is wall thickness
        # Simplified: P = base_probability / (1 + wall_thickness)
        base_prob = config.TUNNELING_PROBABILITY_BASE
        tunnel_prob = base_prob / (1 + wall_thickness)
        
        # Random chance
        success = np.random.random() < tunnel_prob
        
        if success:
            # Calculate position on other side of wall
            # Simple implementation: move to opposite side
            new_x = (wall_position[0] + config.GRID_WIDTH // 2) % config.GRID_WIDTH
            new_y = (wall_position[1] + config.GRID_HEIGHT // 2) % config.GRID_HEIGHT
            new_position = (new_x, new_y)
            
            return (True, new_position)
        else:
            # Tunneling failed - must measure and check collision
            collapsed_pos = self.measure_snake(snake, MeasurementTrigger.TUNNELING_FAILED)
            
            if snake.check_collision(collapsed_pos):
                return (False, None)
            
            return (False, collapsed_pos)
    
    def get_measurement_statistics(self) -> Dict:
        """
        Get statistics about measurements performed
        
        Returns:
            Dictionary with measurement statistics
        """
        if not self.measurement_history:
            return {
                'total_measurements': 0,
                'triggers': {},
                'average_entropy': 0.0
            }
        
        triggers = {}
        total_entropy = 0.0
        
        for measurement in self.measurement_history:
            trigger = measurement['trigger']
            triggers[trigger] = triggers.get(trigger, 0) + 1
            total_entropy += measurement.get('entropy_before', 0.0)
        
        return {
            'total_measurements': len(self.measurement_history),
            'triggers': triggers,
            'average_entropy': total_entropy / len(self.measurement_history) if self.measurement_history else 0.0
        }

