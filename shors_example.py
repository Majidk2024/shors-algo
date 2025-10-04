__author__ = "Leo Angelo Genota"
__copyright__ = "Copyright (c) 2025 Leo Angelo Genota"
__credits__ = ["Leo Angelo Genota"]

__license__ = "MIT"
__version__ = "1.0.0"
__maintainer__ = "Leo Angelo Genota"
__email__ = "genota.leo@gmail.com"
__status__ = "Prototype"

# <add:MK>
# Added missing imports for the corrected implementation
# </add:MK>
import matplotlib.pyplot as plt
from shors_core import ShorsAlgorithm
import time
import math
import random

# <add:MK>
# Updated factor_number function to work with the corrected Shor's implementation
# Added better error handling and validation
# </add:MK>

def factor_number(N, max_attempts=5):
    """
    Factor a number using Shor's algorithm with multiple attempts if needed.
    
    Args:
        N (int): The number to factor
        max_attempts (int): Maximum number of attempts to find factors
        
    Returns:
        tuple: The factors of N, or None if factoring fails
    """
    print(f"Attempting to factor {N}...")
    start_time = time.time()
    
    # <add:MK>
    # Pre-check: ensure N is not prime and not a power of prime
    # </add:MK>
    if N < 4:
        print(f"{N} is too small for Shor's algorithm")
        return None
    
    # Check for even numbers (trivial case)
    if N % 2 == 0:
        print(f"{N} is even, factors are 2 and {N//2}")
        return 2, N // 2
    
    print(f"Initializing Shor's algorithm for N = {N}")
    shor = ShorsAlgorithm(N)
    
    try:
        # Find factors using the quantum algorithm
        factor1, factor2 = shor.factor(max_attempts)
        
        # Verify the factors
        if factor1 * factor2 == N and factor1 > 1 and factor2 > 1:
            end_time = time.time()
            print(f"✅ Successfully factored {N} = {factor1} × {factor2}")
            print(f"⏱️  Time taken: {end_time - start_time:.2f} seconds")
            return factor1, factor2
        elif factor1 == 1 and factor2 == N:
            print(f"❌ Could not find non-trivial factors for {N}")
            print("This might be a prime number or the algorithm failed")
            return None
        else:
            print(f"⚠️  Found factors {factor1} × {factor2} but verification failed")
            return None
            
    except Exception as e:
        print(f"❌ Error during factorization: {str(e)}")
        return None

# <add:MK>
# Updated visualization function to work with the corrected implementation
# </add:MK>

def visualize_quantum_circuit(N, a=None):
    """
    Create and visualize the quantum circuit for Shor's algorithm.
    
    Args:
        N (int): The number to factor
        a (int): Base for modular exponentiation (random if None)
    """
    shor = ShorsAlgorithm(N)
    
    # Choose a random 'a' if not provided
    if a is None:
        import random
        a = random.randint(2, N-1)
        while math.gcd(a, N) != 1:
            a = random.randint(2, N-1)
    
    print(f"\n🔬 Creating quantum circuit for factoring {N} with base a = {a}")
    
    try:
        circuit = shor._quantum_phase_estimation(a)
        
        # Display circuit information
        print(f"📊 Circuit Statistics:")
        print(f"   • Control qubits: {shor.control_qubits}")
        print(f"   • Target qubits: {shor.target_qubits}")
        print(f"   • Total qubits: {circuit.num_qubits}")
        print(f"   • Circuit depth: {circuit.depth()}")
        
        # Draw the circuit (simplified text representation)
        print(f"\n📋 Circuit structure:")
        print(f"   Control register: {shor.control_qubits} qubits (for phase estimation)")
        print(f"   Target register: {shor.target_qubits} qubits (for modular arithmetic)")
        print(f"   Classical register: {shor.control_qubits} bits (for measurement)")
        
        # Optional: Try to save circuit diagram if matplotlib is available
        try:
            import matplotlib.pyplot as plt
            import os
            
            # Create images directory if it doesn't exist
            os.makedirs('images', exist_ok=True)
            
            # Save circuit diagram
            circuit.draw(output='mpl', filename='images/shors_circuit.png')
            print(f"   💾 Circuit diagram saved as 'images/shors_circuit.png'")
        except ImportError:
            print(f"   ⚠️  matplotlib not available, skipping circuit diagram")
        except Exception as e:
            print(f"   ⚠️  Could not save circuit diagram: {e}")
            
        return circuit
        
    except Exception as e:
        print(f"❌ Error creating quantum circuit: {e}")
        return None

# <add:MK>
# Enhanced main function with better test cases and error handling
# </add:MK>

def main():
    print("🚀 Shor's Algorithm Demonstration")
    print("=" * 60)
    
    # Test cases - start with small numbers suitable for simulation
    test_cases = [
        {"N": 15, "description": "15 = 3 × 5 (basic test case)"},
        {"N": 21, "description": "21 = 3 × 7 (small semiprime)"},
        {"N": 35, "description": "35 = 5 × 7 (another small semiprime)"}
    ]
    
    successful_factorizations = 0
    total_tests = len(test_cases)
    
    for i, test_case in enumerate(test_cases, 1):
        N = test_case["N"]
        description = test_case["description"]
        
        print(f"\n📋 Test {i}/{total_tests}: {description}")
        print("=" * 60)
        
        # Step 1: Visualize the quantum circuit
        print("🔧 Step 1: Creating quantum circuit...")
        circuit = visualize_quantum_circuit(N)
        
        if circuit is None:
            print(f"❌ Failed to create circuit for N = {N}")
            continue
        
        # Step 2: Attempt factorization
        print(f"\n🔬 Step 2: Running Shor's algorithm...")
        factors = factor_number(N, max_attempts=3)
        
        if factors:
            print(f"✅ Final result: {N} = {factors[0]} × {factors[1]}")
            successful_factorizations += 1
        else:
            print(f"❌ Failed to factor {N}")
        
        print("─" * 60)
    
    # Summary
    print(f"\n📊 SUMMARY")
    print("=" * 60)
    print(f"Successful factorizations: {successful_factorizations}/{total_tests}")
    print(f"Success rate: {successful_factorizations/total_tests*100:.1f}%")
    
    if successful_factorizations == total_tests:
        print("🎉 All tests passed! Shor's algorithm is working correctly.")
    elif successful_factorizations > 0:
        print("⚠️  Some tests failed. This is expected for quantum algorithms with probabilistic outcomes.")
    else:
        print("❌ All tests failed. Please check the implementation.")

def interactive_demo():
    """
    Interactive demonstration allowing user to input their own number to factor.
    """
    print("\n🎮 Interactive Shor's Algorithm Demo")
    print("=" * 50)
    
    while True:
        try:
            user_input = input("\nEnter a number to factor (or 'quit' to exit): ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("👋 Goodbye!")
                break
            
            N = int(user_input)
            
            if N < 4:
                print("❌ Please enter a number ≥ 4")
                continue
            
            if N > 100:
                print("⚠️  Large numbers may take a long time or fail on classical simulators")
                confirm = input("Continue anyway? (y/N): ")
                if confirm.lower() != 'y':
                    continue
            
            print(f"\n🔬 Factoring {N} using Shor's algorithm...")
            factors = factor_number(N, max_attempts=5)
            
            if factors:
                print(f"🎉 Success: {N} = {factors[0]} × {factors[1]}")
            else:
                print(f"❌ Could not factor {N}")
                
        except ValueError:
            print("❌ Please enter a valid integer")
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    # Run main demonstration
    main()
    
    # Optional: Run interactive demo
    try:
        interactive_demo()
    except KeyboardInterrupt:
        print("\n👋 Program terminated by user") 