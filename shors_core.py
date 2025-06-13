__author__ = "Leo Angelo Genota"
__copyright__ = "Copyright (c) 2025 Leo Angelo Genota"
__credits__ = ["Leo Angelo Genota"]

__license__ = "MIT"
__version__ = "1.0.0"
__maintainer__ = "Leo Angelo Genota"
__email__ = "genota.leo@gmail.com"
__status__ = "Prototype"

import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import Aer
from qiskit.quantum_info import Statevector
from qiskit.circuit.library import QFT
import math

def controlled_modular_exponentiation(self, control_qubit, target_register, N, power):
    """
    Apply controlled modular exponentiation: |x⟩|y⟩ → |x⟩|y * a^x mod N⟩
    
    Args:
        control_qubit: The control qubit
        target_register: The target register
        N (int): The modulus
        power (int): The power to raise to
    """
    # For each qubit in the target register
    for i, qubit in enumerate(target_register):
        # Apply controlled modular multiplication
        self.controlled_modular_multiplication(
            control_qubit, qubit, N, (power * (2**i)) % N
        )

def controlled_modular_multiplication(self, control_qubit, target_qubit, N, factor):
    """
    Apply controlled modular multiplication: |x⟩|y⟩ → |x⟩|y * factor mod N⟩
    
    Args:
        control_qubit: The control qubit
        target_qubit: The target qubit
        N (int): The modulus
        factor (int): The factor to multiply by
    """
    # Apply controlled rotation
    angle = 2 * np.pi * factor / N
    self.cp(angle, control_qubit, target_qubit)

# Add the methods to QuantumCircuit class
QuantumCircuit.controlled_modular_exponentiation = controlled_modular_exponentiation
QuantumCircuit.controlled_modular_multiplication = controlled_modular_multiplication

class ShorsAlgorithm:
    def __init__(self, N):
        """
        Initialize Shor's algorithm for factoring N.
        
        Args:
            N (int): The number to factor
        """
        self.N = N
        self.n = math.ceil(math.log2(N))
        self.control_qubits = 2 * self.n
        self.target_qubits = self.n
        
    def _quantum_phase_estimation(self):
        """
        Create the quantum circuit for phase estimation.
        
        Returns:
            QuantumCircuit: The quantum circuit for phase estimation
        """
        # Create quantum registers
        control = QuantumRegister(self.control_qubits, 'control')
        target = QuantumRegister(self.target_qubits, 'target')
        classical = ClassicalRegister(self.control_qubits, 'classical')
        
        # Create quantum circuit
        circuit = QuantumCircuit(control, target, classical)
        
        # Initialize target register to |1⟩
        circuit.x(target[0])
        
        # Apply Hadamard gates to control register
        for qubit in control:
            circuit.h(qubit)
        
        # Apply controlled modular exponentiation
        for i, qubit in enumerate(control):
            circuit.controlled_modular_exponentiation(
                qubit, target, self.N, 2**i
            )
        
        # Apply inverse QFT manually
        # First, swap the qubits
        for i in range(self.control_qubits // 2):
            circuit.swap(control[i], control[self.control_qubits - 1 - i])
        
        # Then apply the inverse QFT gates
        for i in range(self.control_qubits):
            circuit.h(control[i])
            for j in range(i + 1, self.control_qubits):
                angle = -np.pi / (2 ** (j - i))
                circuit.cp(angle, control[j], control[i])
        
        # Measure control register
        circuit.measure(control, classical)
        
        return circuit
    
    def _find_period(self, phase):
        """
        Find the period from the measured phase.
        
        Args:
            phase (float): The measured phase
            
        Returns:
            int: The period
        """
        # Convert phase to fraction
        frac = self._continued_fraction(phase, self.N)
        return frac.denominator
    
    def _continued_fraction(self, x, max_denominator):
        """
        Convert a decimal to a continued fraction.
        
        Args:
            x (float): The decimal to convert
            max_denominator (int): Maximum denominator to consider
            
        Returns:
            Fraction: The best fraction approximation
        """
        from fractions import Fraction
        
        # Convert to fraction
        frac = Fraction(x).limit_denominator(max_denominator)
        return frac
    
    def factor(self):
        """
        Factor N using Shor's algorithm.
        
        Returns:
            tuple: The factors of N
        """
        # Choose a random number a < N
        a = np.random.randint(2, self.N)
        
        # Check if a and N are coprime
        if math.gcd(a, self.N) != 1:
            return math.gcd(a, self.N), self.N // math.gcd(a, self.N)
        
        # Create and run the quantum circuit
        circuit = self._quantum_phase_estimation()
        backend = Aer.get_backend('aer_simulator')
        job = backend.run(circuit, shots=1)
        result = job.result()
        
        # Get the measured phase
        counts = result.get_counts()
        phase = int(list(counts.keys())[0], 2) / (2**self.control_qubits)
        
        # Find the period
        r = self._find_period(phase)
        
        # If period is odd or a^(r/2) ≡ -1 (mod N), try again
        if r % 2 == 1 or pow(a, r//2, self.N) == self.N - 1:
            return self.factor()
        
        # Calculate the factors
        factor1 = math.gcd(pow(a, r//2, self.N) + 1, self.N)
        factor2 = math.gcd(pow(a, r//2, self.N) - 1, self.N)
        
        return factor1, factor2

# ... existing code ... 