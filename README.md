# Shor's Algorithm Implementation

This project implements Shor's algorithm using Python and Qiskit, demonstrating both the theoretical implementation and practical applications of quantum factoring.

## Overview

Shor's algorithm, developed by Peter Shor in 1994, is a quantum algorithm for integer factorization. It can factor large numbers exponentially faster than the best-known classical algorithms, which has significant implications for cryptography, particularly RSA encryption. The algorithm combines quantum computing techniques with classical number theory to achieve this speedup.

## Background

### Classical vs Quantum Computing
- **Classical Computing**: Uses bits (0 or 1) and processes information sequentially
- **Quantum Computing**: Uses qubits that can exist in superposition (both 0 and 1 simultaneously) and can be entangled
- **Quantum Advantage**: The ability to perform certain computations exponentially faster than classical computers

### Key Terms
- **Qubit**: Quantum bit, the basic unit of quantum information
- **Superposition**: Quantum state where a qubit exists in multiple states simultaneously
- **Entanglement**: Quantum phenomenon where qubits become correlated
- **Quantum Phase Estimation**: Technique to estimate the phase of an eigenvalue of a unitary operator
- **Quantum Fourier Transform (QFT)**: Quantum version of the discrete Fourier transform
- **Period Finding**: The process of finding the period of a periodic function
- **Modular Exponentiation**: Computing a^b mod N efficiently

## Project Structure

- `shors_core.py`: Core implementation of Shor's algorithm
- `shors_example.py`: Practical example using the algorithm to factor numbers
- `requirements.txt`: Project dependencies

## Requirements

- Python 3.8+
- Qiskit >= 1.0.0
- Qiskit-Aer >= 0.12.0
- NumPy >= 1.24.0
- Matplotlib >= 3.7.0
- Pylatexenc >= 2.10

## Installation

1. Clone the repository:
```bash
git clone https://github.com/leooangeloo/shors-algo.git
cd shors-algo
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

The project provides two main components:

1. Core Implementation (`shors_core.py`):
   - Implements the quantum part of Shor's algorithm
   - Handles quantum phase estimation with manual inverse QFT implementation
   - Manages quantum circuit creation and execution
   - Includes modular exponentiation and multiplication operations

2. Practical Example (`shors_example.py`):
   - Demonstrates how to use the algorithm to factor numbers
   - Shows how to handle the classical part of the algorithm
   - Includes visualization of quantum circuits
   - Provides multiple attempts for successful factoring

## Example

```python
from shors_core import ShorsAlgorithm
from shors_example import factor_number

# Factor a number
number = 15
factors = factor_number(number)
print(f"Factors of {number}: {factors}")

# Visualize the quantum circuit
from shors_example import visualize_quantum_circuit
visualize_quantum_circuit(number)  # Saves circuit diagram as 'shors_circuit.png'
```

## Sample Output

When running the example code, you'll see output similar to this:

```bash
==================================================
Factoring 15
==================================================

Quantum Circuit for Shor's Algorithm:
             ┌───┐                                                                                          »
  control_0: ┤ H ├─■──────────■─────────────────────■────────────────────────────────■──────────────────────»
             ├───┤ │          │                     │                                │                      »
  control_1: ┤ H ├─┼──────────┼──────────■──────────┼──────────■─────────────────────┼───────────■──────────»
             ├───┤ │          │          │          │          │                     │           │          »
  control_2: ┤ H ├─┼──────────┼──────────┼──────────┼──────────┼──────────■──────────┼───────────┼──────────»
             ├───┤ │          │          │          │          │          │          │           │          »
  control_3: ┤ H ├─┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼───────────┼──────────»
             ├───┤ │          │          │          │          │          │          │           │          »
  control_4: ┤ H ├─┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼───────────┼──────────»
             ├───┤ │          │          │          │          │          │          │           │          »
  control_5: ┤ H ├─┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼───────────┼──────────»
             ├───┤ │          │          │          │          │          │          │           │          »
  control_6: ┤ H ├─┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼───────────┼──────────»
             ├───┤ │          │          │          │          │          │          │           │          »
  control_7: ┤ H ├─┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼───────────┼──────────»
             ├───┤ │P(2π/15)  │          │P(4π/15)  │          │          │P(8π/15)  │           │          »
   target_0: ┤ X ├─■──────────┼──────────■──────────┼──────────┼──────────■──────────┼───────────┼──────────»
             └───┘            │P(4π/15)             │          │P(8π/15)             │           │          »
   target_1: ─────────────────■─────────────────────┼──────────■─────────────────────┼───────────┼──────────»
                                                    │P(8π/15)                        │           │P(16π/15) »
   target_2: ───────────────────────────────────────■────────────────────────────────┼───────────■──────────»
                                                                                     │P(16π/15)             »
   target_3: ────────────────────────────────────────────────────────────────────────■──────────────────────»
                                                                                                            »
classical: 8/═══════════════════════════════════════════════════════════════════════════════════════════════»

Attempting to factor 15...

Attempt 1/5
Successfully factored 15 = 3 × 5
Time taken: 0.02 seconds

Final result: 15 = 3 × 5
Circuit diagram saved as 'shors_circuit.png'
```

### Understanding the Output

1. **Circuit Visualization**:
   - The quantum circuit is displayed using ASCII art
   - Shows the arrangement of qubits and quantum gates
   - `H` represents Hadamard gates
   - `P(θ)` represents phase gates with angle θ
   - `■` represents controlled operations

2. **Factoring Process**:
   - Shows the number being factored
   - Displays attempt number and maximum attempts
   - Reports successful factorization with factors
   - Shows computation time

3. **Circuit Diagram**:
   - A visual representation of the quantum circuit is saved as 'shors_circuit.png'
   - Can be used for detailed analysis of the quantum operations

The output demonstrates both the quantum circuit implementation and the classical post-processing steps of Shor's algorithm. The circuit visualization helps understand how the quantum operations are arranged, while the factoring results show the practical application of the algorithm.

## How Shor's Algorithm Works

### Mathematical Foundation
Shor's algorithm is based on the following mathematical principles:
1. If N is a composite number, then there exists a non-trivial square root of 1 modulo N
2. The order (period) of a number a modulo N is the smallest positive integer r such that a^r ≡ 1 (mod N)
3. If r is even and a^(r/2) ≠ -1 (mod N), then gcd(a^(r/2) ± 1, N) gives non-trivial factors of N

### Algorithm Steps

1. **Classical Part**:
   - Choose a random number a < N
   - Find the greatest common divisor (GCD) of a and N
   - If GCD > 1, we've found a factor
   - Otherwise, proceed to quantum part

2. **Quantum Part**:
   - Use quantum phase estimation to find the period of f(x) = a^x mod N
   - Implement inverse QFT manually with:
     - Qubit swapping for order reversal
     - Hadamard gates
     - Controlled phase rotations
   - The period is used to find the factors

3. **Post-Processing**:
   - Use the period to calculate potential factors
   - Verify the results classically
   - Retry with different random numbers if needed

## Implementation Details

- Uses Qiskit's quantum circuit simulator (Aer)
- Implements controlled modular exponentiation and multiplication
- Manual implementation of inverse QFT for better control
- Includes visualization capabilities for quantum circuits
- Handles multiple attempts for successful factoring

## Importance and Applications

### Cryptography
- **RSA Encryption**: Currently relies on the difficulty of factoring large numbers
- **Post-Quantum Cryptography**: Development of new cryptographic systems resistant to quantum attacks
- **Security Implications**: Potential to break current public-key cryptography systems

### Quantum Computing
- **Quantum Supremacy**: Demonstrates the power of quantum computing
- **Algorithm Design**: Influences the development of other quantum algorithms
- **Error Correction**: Highlights the importance of quantum error correction

### Scientific Impact
- **Number Theory**: Provides new insights into prime factorization
- **Quantum Physics**: Demonstrates practical applications of quantum mechanics
- **Computer Science**: Influences the development of quantum programming languages and tools

## Limitations

- Current quantum computers have limited qubits and high error rates
- The implementation uses quantum simulators
- Large numbers may require more qubits than available
- Success rate depends on the choice of random number a

## References and Further Reading

1. Shor, P. W. (1994). "Algorithms for quantum computation: discrete logarithms and factoring". Proceedings 35th Annual Symposium on Foundations of Computer Science.
2. Nielsen, M. A., & Chuang, I. L. (2010). "Quantum Computation and Quantum Information". Cambridge University Press.
3. Qiskit Documentation: https://qiskit.org/documentation/
4. Quantum Algorithm Zoo: https://quantumalgorithmzoo.org/

## License

This project is licensed under the MIT License - see the LICENSE file for details. 