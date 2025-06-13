__author__ = "Leo Angelo Genota"
__copyright__ = "Copyright (c) 2025 Leo Angelo Genota"
__credits__ = ["Leo Angelo Genota"]

__license__ = "MIT"
__version__ = "1.0.0"
__maintainer__ = "Leo Angelo Genota"
__email__ = "genota.leo@gmail.com"
__status__ = "Prototype"

import matplotlib.pyplot as plt
from shors_core import ShorsAlgorithm
import time

def factor_number(N, max_attempts=5):
    """
    Factor a number using Shor's algorithm with multiple attempts if needed.
    
    Args:
        N (int): The number to factor
        max_attempts (int): Maximum number of attempts to find factors
        
    Returns:
        tuple: The factors of N
    """
    print(f"Attempting to factor {N}...")
    start_time = time.time()
    
    for attempt in range(max_attempts):
        print(f"\nAttempt {attempt + 1}/{max_attempts}")
        
        # Initialize Shor's algorithm
        shor = ShorsAlgorithm(N)
        
        try:
            # Find factors
            factor1, factor2 = shor.factor()
            
            # Verify the factors
            if factor1 * factor2 == N:
                end_time = time.time()
                print(f"Successfully factored {N} = {factor1} × {factor2}")
                print(f"Time taken: {end_time - start_time:.2f} seconds")
                return factor1, factor2
            else:
                print("Found factors but verification failed. Trying again...")
                
        except Exception as e:
            print(f"Error during attempt {attempt + 1}: {str(e)}")
            continue
    
    print(f"Failed to factor {N} after {max_attempts} attempts")
    return None

def visualize_quantum_circuit(N):
    """
    Create and visualize the quantum circuit for Shor's algorithm.
    
    Args:
        N (int): The number to factor
    """
    shor = ShorsAlgorithm(N)
    circuit = shor._quantum_phase_estimation()
    
    # Draw the circuit
    print("\nQuantum Circuit for Shor's Algorithm:")
    print(circuit)
    
    # You can also save the circuit diagram to a file
    circuit.draw(output='mpl', filename='images/shors_circuit.png')
    print("Circuit diagram saved as 'shors_circuit.png' in the images folder.")

def main():
    # Example numbers to factor
    numbers = [15, 21, 35]
    
    for N in numbers:
        print("\n" + "="*50)
        print(f"Factoring {N}")
        print("="*50)
        
        # Visualize the quantum circuit
        visualize_quantum_circuit(N)
        
        # Factor the number
        factors = factor_number(N)
        
        if factors:
            print(f"\nFinal result: {N} = {factors[0]} × {factors[1]}")

if __name__ == "__main__":
    main() 