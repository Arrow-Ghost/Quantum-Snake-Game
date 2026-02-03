"""
Core quantum computation engine using Qiskit
Handles circuit creation, execution, and measurement
"""
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, execute, Aer
from qiskit.quantum_info import Statevector
import numpy as np
from typing import List, Tuple, Dict, Optional
import config


class QuantumEngine:
    """
    Core quantum engine for executing Qiskit circuits
    """
    
    def __init__(self):
        self.backend = Aer.get_backend(config.QUANTUM_BACKEND)
        self.simulator = Aer.get_backend('statevector_simulator')
    
    def create_position_circuit(self, qubits: int = config.SUPERPOSITION_QUBITS) -> QuantumCircuit:
        """
        Create a quantum circuit representing position superposition
        |ψ⟩ = α|x₁,y₁⟩ + β|x₂,y₂⟩ + ...
        
        Args:
            qubits: Number of qubits for position encoding
            
        Returns:
            QuantumCircuit with superposition state
        """
        qr = QuantumRegister(qubits, 'pos')
        cr = ClassicalRegister(qubits, 'meas')
        circuit = QuantumCircuit(qr, cr)
        
        # Create superposition using Hadamard gates
        for i in range(qubits):
            circuit.h(qr[i])
        
        return circuit
    
    def measure_circuit(self, circuit: QuantumCircuit, shots: int = config.MEASUREMENT_SHOTS) -> Dict[str, int]:
        """
        Measure a quantum circuit and return probability distribution
        
        Args:
            circuit: QuantumCircuit to measure
            shots: Number of measurement shots
            
        Returns:
            Dictionary mapping measurement outcomes to counts
        """
        # Add measurement gates if not present
        if not circuit.clbits:
            cr = ClassicalRegister(circuit.num_qubits, 'meas')
            circuit.add_register(cr)
            circuit.measure_all()
        
        job = execute(circuit, self.backend, shots=shots)
        result = job.result()
        counts = result.get_counts(circuit)
        
        return counts
    
    def get_probability_distribution(self, circuit: QuantumCircuit) -> Dict[str, float]:
        """
        Get exact probability distribution from statevector
        
        Args:
            circuit: QuantumCircuit to analyze
            
        Returns:
            Dictionary mapping states to probabilities
        """
        statevector = Statevector.from_instruction(circuit)
        probs = statevector.probabilities_dict()
        
        return probs
    
    def apply_gate(self, circuit: QuantumCircuit, gate_type: str, 
                   target_qubits: List[int], control_qubits: Optional[List[int]] = None) -> QuantumCircuit:
        """
        Apply a quantum gate to the circuit
        
        Args:
            circuit: QuantumCircuit to modify
            gate_type: Type of gate ('h', 'x', 'z', 'cnot', 'y', etc.)
            target_qubits: List of qubit indices to apply gate to
            control_qubits: Optional control qubits for controlled gates
            
        Returns:
            Modified QuantumCircuit
        """
        gate_type = gate_type.lower()
        
        for target in target_qubits:
            if gate_type == 'h':
                circuit.h(target)
            elif gate_type == 'x':
                circuit.x(target)
            elif gate_type == 'z':
                circuit.z(target)
            elif gate_type == 'y':
                circuit.y(target)
        
        if gate_type == 'cnot' and control_qubits:
            for control in control_qubits:
                for target in target_qubits:
                    circuit.cx(control, target)
        
        return circuit
    
    def create_bell_state(self) -> QuantumCircuit:
        """
        Create a Bell state for entangled food pairs
        |ψ⟩ = (1/√2)(|00⟩ + |11⟩)
        
        Returns:
            QuantumCircuit in Bell state
        """
        qr = QuantumRegister(2, 'entangled')
        cr = ClassicalRegister(2, 'meas')
        circuit = QuantumCircuit(qr, cr)
        
        # Create Bell state
        circuit.h(0)
        circuit.cx(0, 1)
        
        return circuit
    
    def collapse_state(self, circuit: QuantumCircuit) -> str:
        """
        Collapse quantum state to a single measurement outcome
        
        Args:
            circuit: QuantumCircuit to collapse
            
        Returns:
            Binary string representing collapsed state
        """
        counts = self.measure_circuit(circuit, shots=1)
        return list(counts.keys())[0]
    
    def calculate_expectation_value(self, circuit: QuantumCircuit, 
                                   observable: np.ndarray) -> float:
        """
        Calculate expectation value ⟨ψ|O|ψ⟩ for an observable
        
        Args:
            circuit: QuantumCircuit representing state |ψ⟩
            observable: Hermitian operator matrix
            
        Returns:
            Expectation value as float
        """
        statevector = Statevector.from_instruction(circuit)
        state = statevector.data
        
        # Calculate ⟨ψ|O|ψ⟩
        expectation = np.real(np.vdot(state, observable @ state))
        
        return expectation
    
    def encode_position(self, x: int, y: int, max_x: int, max_y: int, qubits: int) -> str:
        """
        Encode 2D position (x, y) into binary string for qubit representation
        
        Args:
            x: X coordinate
            y: Y coordinate
            max_x: Maximum X value
            max_y: Maximum Y value
            qubits: Number of qubits available
            
        Returns:
            Binary string encoding position
        """
        # Encode position into binary
        total_positions = max_x * max_y
        position_index = y * max_x + x
        
        # Convert to binary with qubits length
        binary = format(position_index, f'0{qubits}b')
        
        return binary[:qubits]
    
    def decode_position(self, binary: str, max_x: int, max_y: int) -> Tuple[int, int]:
        """
        Decode binary string back to 2D position
        
        Args:
            binary: Binary string from measurement
            max_x: Maximum X value
            max_y: Maximum Y value
            
        Returns:
            Tuple (x, y) position
        """
        position_index = int(binary, 2)
        x = position_index % max_x
        y = position_index // max_x
        
        # Clamp to valid range
        x = max(0, min(x, max_x - 1))
        y = max(0, min(y, max_y - 1))
        
        return (x, y)

