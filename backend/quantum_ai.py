"""
Many-Worlds Quantum AI Enemy Snake
AI simulates multiple parallel futures and chooses optimal move
"""
from typing import List, Tuple, Dict, Optional
import numpy as np
from quantum_snake import QuantumSnake
from quantum_food import QuantumFoodManager
from quantum_gates import QuantumGateManager
import config


class QuantumAI:
    """
    Quantum AI that uses many-worlds simulation
    Explores parallel futures to find optimal moves
    """
    
    def __init__(self, start_x: int, start_y: int):
        self.snake = QuantumSnake(start_x, start_y)
        self.simulation_depth = config.AI_SIMULATION_DEPTH
        self.simulation_branches = config.AI_SIMULATION_BRANCHES
    
    def simulate_future(self, direction: Tuple[int, int], 
                       food_manager: QuantumFoodManager,
                       gate_manager: QuantumGateManager,
                       player_snake: Optional[QuantumSnake] = None,
                       depth: int = 0) -> float:
        """
        Simulate a future branch from given direction
        
        Args:
            direction: Move direction to simulate
            food_manager: Food manager for simulation
            gate_manager: Gate manager for simulation
            player_snake: Player snake (for collision avoidance)
            depth: Current simulation depth
            
        Returns:
            Survival score (higher = better)
        """
        if depth >= self.simulation_depth:
            return 0.0
        
        # Create simulation copy
        sim_snake = self._copy_snake(self.snake)
        
        # Try move
        sim_snake.move(direction)
        
        # Check collisions
        if sim_snake.check_collision():
            return -100.0  # Death penalty
        
        # Check food
        score = 0.0
        food_pos = food_manager.check_food_collision(sim_snake.current_head)
        if food_pos:
            score += 10.0
            sim_snake.grow()
        
        # Check gates
        gate = gate_manager.check_gate_collision(sim_snake.current_head)
        if gate:
            score += 5.0
        
        # Recursive simulation
        if depth < self.simulation_depth - 1:
            future_score = self._simulate_multiple_futures(
                sim_snake, food_manager, gate_manager, player_snake, depth + 1
            )
            score += future_score * 0.5  # Discount future rewards
        
        return score
    
    def _simulate_multiple_futures(self, snake: QuantumSnake,
                                   food_manager: QuantumFoodManager,
                                   gate_manager: QuantumGateManager,
                                   player_snake: Optional[QuantumSnake],
                                   depth: int) -> float:
        """
        Simulate multiple parallel futures from current state
        
        Args:
            snake: Current snake state
            food_manager: Food manager
            gate_manager: Gate manager
            player_snake: Player snake
            depth: Current depth
            
        Returns:
            Average survival score across futures
        """
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # Up, Down, Left, Right
        
        scores = []
        for direction in directions:
            branch_score = self.simulate_future(
                direction, food_manager, gate_manager, player_snake, depth
            )
            scores.append(branch_score)
        
        # Return average score
        return np.mean(scores) if scores else 0.0
    
    def choose_move(self, food_manager: QuantumFoodManager,
                   gate_manager: QuantumGateManager,
                   player_snake: Optional[QuantumSnake] = None) -> Tuple[int, int]:
        """
        Choose optimal move using many-worlds simulation
        
        Args:
            food_manager: Food manager
            gate_manager: Gate manager
            player_snake: Player snake (for collision avoidance)
            
        Returns:
            Best move direction (dx, dy)
        """
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # Up, Down, Left, Right
        
        best_direction = directions[0]
        best_score = float('-inf')
        
        # Evaluate each possible direction
        for direction in directions:
            score = self.simulate_future(
                direction, food_manager, gate_manager, player_snake, depth=0
            )
            
            if score > best_score:
                best_score = score
                best_direction = direction
        
        return best_direction
    
    def update(self, food_manager: QuantumFoodManager,
              gate_manager: QuantumGateManager,
              player_snake: Optional[QuantumSnake] = None) -> None:
        """
        Update AI snake state
        
        Args:
            food_manager: Food manager
            gate_manager: Gate manager
            player_snake: Player snake
        """
        # Choose and execute move
        direction = self.choose_move(food_manager, gate_manager, player_snake)
        self.snake.move(direction)
        
        # Check food
        if food_manager.eat_food(self.snake.current_head):
            self.snake.grow()
            food_manager.remove_eaten_food()
        
        # Check gates
        gate = gate_manager.collect_gate(self.snake.current_head)
        if gate:
            gate.apply_to_snake(self.snake)
            gate_manager.remove_collected_gates()
        
        # Update gate effects
        self.snake.update_gate_effects()
    
    def _copy_snake(self, snake: QuantumSnake) -> QuantumSnake:
        """
        Create a copy of snake for simulation
        
        Args:
            snake: Snake to copy
            
        Returns:
            Copy of snake
        """
        # Simple copy - in practice would need deep copy
        copy_snake = QuantumSnake(snake.current_head[0], snake.current_head[1], len(snake.body))
        copy_snake.body = snake.body.copy()
        copy_snake.current_head = snake.current_head
        copy_snake.is_measured = snake.is_measured
        return copy_snake
    
    def get_snake(self) -> QuantumSnake:
        """Get AI snake instance"""
        return self.snake

