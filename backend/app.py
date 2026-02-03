"""
Flask API server for Quantum Snake Game
Provides endpoints for quantum operations and game state
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
from typing import Dict, List, Tuple, Optional
import json

from quantum_snake import QuantumSnake
from quantum_food import QuantumFoodManager
from quantum_gates import QuantumGateManager
from quantum_measurement import QuantumMeasurement, MeasurementTrigger
from quantum_ai import QuantumAI
from quantum_engine import QuantumEngine
import config

app = Flask(__name__)
CORS(app)

# Game state
game_state = {
    'player_snake': None,
    'ai_snake': None,
    'food_manager': None,
    'gate_manager': None,
    'measurement': None,
    'score': 0,
    'game_over': False
}


def initialize_game(difficulty: int = 1):
    """Initialize new game state"""
    start_x = config.GRID_WIDTH // 2
    start_y = config.GRID_HEIGHT // 2
    
    game_state['player_snake'] = QuantumSnake(start_x, start_y)
    game_state['ai_snake'] = QuantumAI(start_x - 5, start_y - 5)
    game_state['food_manager'] = QuantumFoodManager()
    game_state['gate_manager'] = QuantumGateManager()
    game_state['gate_manager'].set_difficulty(difficulty)
    game_state['measurement'] = QuantumMeasurement()
    game_state['score'] = 0
    game_state['game_over'] = False
    game_state['difficulty'] = difficulty
    
    # Spawn initial food
    game_state['food_manager'].spawn_entangled_pair(
        exclude_positions=game_state['player_snake'].body
    )
    
    # Spawn initial gate
    game_state['gate_manager'].spawn_gate(
        exclude_positions=game_state['player_snake'].body
    )


@app.route('/quantum/move', methods=['POST'])
def quantum_move():
    """
    Move snake in quantum superposition
    POST body: {'direction': [dx, dy]}
    """
    try:
        data = request.json
        direction = tuple(data.get('direction', [0, 1]))
        
        if game_state['player_snake'] is None:
            initialize_game()
        
        snake = game_state['player_snake']
        
        # Move snake
        snake.move(direction)
        
        # Check collision after move
        if snake.is_measured:
            # Check if measured position causes collision
            if snake.check_collision(snake.current_head):
                game_state['game_over'] = True
                return jsonify({
                    'success': False,
                    'game_over': True,
                    'message': 'Collision detected'
                })
        else:
            # In superposition - check if all positions are invalid
            if len(snake.head_superposition) == 0:
                # All positions invalid - force measurement
                collapsed_pos = game_state['measurement'].measure_snake(
                    snake, MeasurementTrigger.WALL_COLLISION
                )
                if snake.check_collision(collapsed_pos):
                    game_state['game_over'] = True
                    return jsonify({
                        'success': False,
                        'game_over': True,
                        'message': 'Collision detected'
                    })
        
        # Update gate effects
        snake.update_gate_effects()
        
        return jsonify({
            'success': True,
            'position': snake.current_head,
            'is_measured': snake.is_measured,
            'superposition': {
                str(k): v for k, v in snake.head_superposition.items()
            } if not snake.is_measured else {},
            'expected_position': snake.get_expected_position(),
            'entropy': snake.get_quantum_entropy()
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/quantum/measure', methods=['POST'])
def quantum_measure():
    """
    Manually trigger measurement/collapse
    POST body: optional {'trigger': 'player_triggered'}
    """
    try:
        if game_state['player_snake'] is None:
            return jsonify({'success': False, 'error': 'Game not initialized'})
        
        snake = game_state['player_snake']
        data = request.json or {}
        trigger = data.get('trigger', MeasurementTrigger.PLAYER_TRIGGERED)
        
        collapsed_pos = game_state['measurement'].measure_snake(snake, trigger)
        
        # Check collision after measurement
        if snake.check_collision(collapsed_pos):
            game_state['game_over'] = True
            return jsonify({
                'success': True,
                'position': collapsed_pos,
                'game_over': True,
                'collision': True
            })
        
        return jsonify({
            'success': True,
            'position': collapsed_pos,
            'entropy_before': game_state['measurement'].measurement_history[-1]['entropy_before'] if game_state['measurement'].measurement_history else 0.0
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/quantum/food', methods=['GET', 'POST'])
def quantum_food():
    """
    GET: Get all food positions and probabilities
    POST: Attempt to eat food at position {'position': [x, y]}
    """
    try:
        if game_state['food_manager'] is None:
            initialize_game()
        
        food_manager = game_state['food_manager']
        
        if request.method == 'POST':
            data = request.json
            position = tuple(data.get('position', [0, 0]))
            
            if game_state['player_snake']:
                # Check if snake head is at position
                snake = game_state['player_snake']
                if snake.current_head == position or (not snake.is_measured and position in snake.head_superposition):
                    eaten = food_manager.eat_food(position)
                    
                    if eaten:
                        snake.grow()
                        game_state['score'] += 10
                        
                        # Trigger measurement on food eaten
                        if not snake.is_measured:
                            game_state['measurement'].measure_snake(
                                snake, MeasurementTrigger.FOOD_EATEN
                            )
                        
                        # Spawn new food
                        food_manager.remove_eaten_food()
                        food_manager.spawn_entangled_pair(
                            exclude_positions=snake.body
                        )
                        
                        return jsonify({
                            'success': True,
                            'eaten': True,
                            'score': game_state['score'],
                            'snake_length': len(snake.body)
                        })
            
            return jsonify({'success': True, 'eaten': False})
        
        else:  # GET
            positions = food_manager.get_all_food_positions()
            probabilities = food_manager.get_food_probabilities()
            
            return jsonify({
                'success': True,
                'positions': positions,
                'probabilities': {
                    str(k): v for k, v in probabilities.items()
                }
            })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/quantum/gate', methods=['GET', 'POST'])
def quantum_gate():
    """
    GET: Get all gate positions
    POST: Collect gate at position {'position': [x, y], 'gate_type': 'h'}
    """
    try:
        if game_state['gate_manager'] is None:
            initialize_game()
        
        gate_manager = game_state['gate_manager']
        
        if request.method == 'POST':
            data = request.json
            position = tuple(data.get('position', [0, 0]))
            
            gate = gate_manager.collect_gate(position)
            
            if gate and game_state['player_snake']:
                result = gate.apply_to_snake(game_state['player_snake'])
                gate_manager.remove_collected_gates()
                
                # Spawn new gate occasionally
                if len(gate_manager.active_gates) == 0:
                    exclude_positions = game_state['player_snake'].body if game_state['player_snake'] else []
                    gate_manager.spawn_gate(exclude_positions=exclude_positions)
                
                return jsonify({
                    'success': True,
                    'gate_type': gate.gate_type,
                    'symbol': gate.get_symbol(),
                    'description': gate.get_description(),
                    'message': result.get('message', 'Gate applied'),
                    'effect': result.get('effect', {}),
                    'uses_remaining': gate.uses_remaining
                })
            
            return jsonify({'success': False, 'message': 'No gate at position'})
        
        else:  # GET
            positions = gate_manager.get_active_gate_positions()
            gates_info = [
                {
                    'position': gate.position,
                    'type': gate.gate_type,
                    'symbol': gate.get_symbol(),
                    'color': gate.get_color(),
                    'difficulty': gate.difficulty,
                    'difficulty_color': gate.get_difficulty_color(),
                    'description': gate.get_description(),
                    'uses_remaining': gate.uses_remaining
                }
                for gate in gate_manager.active_gates if not gate.collected
            ]
            
            return jsonify({
                'success': True,
                'positions': positions,
                'gates': gates_info,
                'gates_collected': gate_manager.gates_collected
            })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/quantum/ai', methods=['POST'])
def quantum_ai():
    """
    Update AI snake using many-worlds simulation
    POST body: optional {'update': true}
    """
    try:
        if game_state['ai_snake'] is None:
            initialize_game()
        
        ai = game_state['ai_snake']
        ai.update(
            game_state['food_manager'],
            game_state['gate_manager'],
            game_state['player_snake']
        )
        
        snake = ai.get_snake()
        
        return jsonify({
            'success': True,
            'position': snake.current_head,
            'body': snake.body,
            'is_measured': snake.is_measured
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/quantum/score', methods=['GET'])
def quantum_score():
    """
    Calculate quantum score as expectation value
    Score = ⟨ψ|S|ψ⟩ where S is score operator
    """
    try:
        if game_state['player_snake'] is None:
            return jsonify({'success': False, 'error': 'Game not initialized'})
        
        snake = game_state['player_snake']
        engine = QuantumEngine()
        
        # Calculate expectation value of score
        # Score operator: S = length * base_score + superposition_bonus
        base_score = game_state['score']
        length_bonus = len(snake.body) * 5
        
        # Superposition bonus: higher entropy = higher expected score
        entropy = snake.get_quantum_entropy()
        superposition_bonus = entropy * 20
        
        # If in superposition, calculate expected score
        if not snake.is_measured and snake.head_superposition:
            # Expected score across all possible positions
            expected_score = sum(
                prob * (base_score + length_bonus)
                for prob in snake.head_superposition.values()
            )
            expected_score += superposition_bonus
        else:
            expected_score = base_score + length_bonus
        
        return jsonify({
            'success': True,
            'base_score': base_score,
            'length_bonus': length_bonus,
            'superposition_bonus': superposition_bonus,
            'expected_score': expected_score,
            'entropy': entropy,
            'is_measured': snake.is_measured
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/quantum/state', methods=['GET'])
def quantum_state():
    """
    Get complete game state
    """
    try:
        if game_state['player_snake'] is None:
            initialize_game()
        
        snake = game_state['player_snake']
        ai = game_state['ai_snake']
        
        return jsonify({
            'success': True,
            'player': {
                'position': snake.current_head,
                'body': snake.body,
                'is_measured': snake.is_measured,
                'superposition': {
                    str(k): v for k, v in snake.head_superposition.items()
                } if not snake.is_measured else {},
                'entropy': snake.get_quantum_entropy(),
                'active_gates': snake.active_gates
            },
            'ai': {
                'position': ai.get_snake().current_head,
                'body': ai.get_snake().body
            } if ai else None,
            'food': {
                'positions': game_state['food_manager'].get_all_food_positions(),
                'probabilities': {
                    str(k): v for k, v in game_state['food_manager'].get_food_probabilities().items()
                }
            },
            'gates': {
                'positions': game_state['gate_manager'].get_active_gate_positions()
            },
            'score': game_state['score'],
            'game_over': game_state['game_over']
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/quantum/reset', methods=['POST'])
def quantum_reset():
    """
    Reset game to initial state
    POST body: optional {'difficulty': 1-5}
    """
    data = request.json or {}
    difficulty = data.get('difficulty', game_state.get('difficulty', 1))
    initialize_game(difficulty=difficulty)
    return jsonify({
        'success': True, 
        'message': 'Game reset',
        'difficulty': difficulty
    })


if __name__ == '__main__':
    initialize_game()
    app.run(debug=True, port=3000, host='0.0.0.0')

