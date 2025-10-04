#!/usr/bin/env python3

# <add:MK>
# Manual Interactive Testing Script for Prime Factoring
# This allows manual verification of both brute force and Shor's algorithm
# </add:MK>

import sys
sys.path.append('.')

from shors_core import ShorsAlgorithm
import math
import time

def is_prime(n):
    """C                               # Shor's algorithm
                start_time = time.time()
                shor_factors = shor_factorize_verbose(N)
                shor_time = time.time() - start_time
                
                print(f"\n⏱️  Shor's algorithm took: {shor_time:.6f} seconds")
                if shor_factors:
                    verify_prime_factors(N, shor_factors)
                else:
                    print("❌ Shor's algorithm failed to find factors")orce
                start_time = time.time()
                bf_factors = brute_force_factorize_verbose(N)
                bf_time = time.time() - start_time
                
                print(f"\n⏱️  Brute force took: {bf_time:.6f} seconds")
                verify_prime_factors(N, bf_factors) a number is prime."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

def brute_force_prime_factorize(N):
    """
    Complete prime factorization using brute force.
    
    Args:
        N (int): Number to factorize
        
    Returns:
        list: List of prime factors
    """
    print(f"\n🔍 COMPLETE PRIME FACTORIZATION OF {N} (Brute Force)")
    print("-" * 60)
    
    if N < 2:
        print(f"❌ Invalid input: {N} < 2")
        return [N]
    
    factors = []
    remaining = N
    
    # Handle factor 2
    print(f"Step 1: Check for factor 2...")
    while remaining % 2 == 0:
        factors.append(2)
        remaining = remaining // 2
        print(f"   Found factor 2, remaining: {remaining}")
    
    # Handle odd factors
    print(f"Step 2: Check odd factors from 3 to √{remaining}...")
    i = 3
    while i * i <= remaining:
        while remaining % i == 0:
            factors.append(i)
            remaining = remaining // i
            print(f"   Found factor {i}, remaining: {remaining}")
        i += 2
    
    # If remaining > 1, it's a prime factor
    if remaining > 1:
        factors.append(remaining)
        print(f"   Final factor: {remaining} (prime)")
    
    print(f"\n✅ Complete prime factorization: {' × '.join(map(str, factors))} = {N}")
    print(f"   Verification: {' × '.join(map(str, factors))} = {math.prod(factors)}")
    
    return factors

def brute_force_factorize_verbose(N):
    """
    Brute force factorization with detailed step-by-step output.
    Returns complete prime factorization.
    
    Args:
        N (int): Number to factorize
        
    Returns:
        list: List of prime factors
    """
    return brute_force_prime_factorize(N)

def shor_prime_factorize(N, max_attempts=5):
    """
    Complete prime factorization using Shor's algorithm.
    
    Args:
        N (int): Number to factorize
        max_attempts (int): Maximum attempts per factor
        
    Returns:
        list: List of prime factors
    """
    print(f"\n🔮 COMPLETE PRIME FACTORIZATION OF {N} (Shor's Algorithm)")
    print("-" * 60)
    
    if N < 2:
        print(f"❌ Invalid input: {N} < 2")
        return [N]
    
    if is_prime(N):
        print(f"✅ {N} is prime - no factorization needed")
        return [N]
    
    factors = []
    to_factor = [N]  # Queue of numbers that need factoring
    
    while to_factor:
        current = to_factor.pop(0)
        print(f"\n🎯 Factoring {current}...")
        
        if is_prime(current):
            print(f"   ✅ {current} is prime")
            factors.append(current)
            continue
        
        # Use Shor's algorithm to find factors
        shor = ShorsAlgorithm(current)
        print(f"   Initialized Shor's algorithm for {current}")
        print(f"   Control qubits: {shor.control_qubits}")
        print(f"   Target qubits: {shor.target_qubits}")
        
        found_factors = None
        
        for attempt in range(max_attempts):
            print(f"\n   --- Attempt {attempt + 1}/{max_attempts} ---")
            
            # Step 1: Choose random a
            import random
            a = random.randint(2, current - 1)
            print(f"   Step 1: Choose random a = {a}")
            
            # Step 2: Check GCD (classical shortcut)
            gcd_result = math.gcd(a, current)
            print(f"   Step 2: Check gcd({a}, {current}) = {gcd_result}")
            
            if gcd_result > 1:
                factor1 = gcd_result
                factor2 = current // gcd_result
                print(f"   🎉 CLASSICAL SHORTCUT SUCCESS!")
                print(f"      Found factors: {factor1} × {factor2} = {current}")
                found_factors = (factor1, factor2)
                break
            else:
                print(f"      No common factor, proceeding to quantum part...")
            
            # Step 3: Run quantum circuit
            print(f"   Step 3: Running quantum phase estimation...")
            
            try:
                shor_factors = shor.factor(max_attempts=1)
                
                if shor_factors and shor_factors[0] * shor_factors[1] == current and shor_factors[0] > 1 and shor_factors[1] > 1:
                    print(f"   🎉 QUANTUM SUCCESS!")
                    print(f"      Factors found: {shor_factors[0]} × {shor_factors[1]} = {current}")
                    found_factors = shor_factors
                    break
                else:
                    print(f"   ❌ Quantum attempt failed, got: {shor_factors}")
                    
            except Exception as e:
                print(f"   ❌ Quantum attempt error: {e}")
        
        if found_factors:
            print(f"\n   ✅ Successfully factored {current} = {found_factors[0]} × {found_factors[1]}")
            
            # Add factors to the queue for further factoring if needed
            for factor in found_factors:
                if factor > 1:
                    if is_prime(factor):
                        print(f"      {factor} is prime")
                        factors.append(factor)
                    else:
                        print(f"      {factor} needs further factoring")
                        to_factor.append(factor)
        else:
            print(f"\n   ❌ Failed to factor {current} after {max_attempts} attempts")
            factors.append(current)  # Add as-is if can't factor
    
    # Sort factors for consistent output
    factors.sort()
    
    print(f"\n✅ Complete prime factorization: {' × '.join(map(str, factors))} = {N}")
    print(f"   Verification: {' × '.join(map(str, factors))} = {math.prod(factors)}")
    
    return factors

def shor_factorize_verbose(N, max_attempts=5):
    """
    Shor's algorithm factorization with detailed step-by-step output.
    Returns complete prime factorization.
    
    Args:
        N (int): Number to factorize
        max_attempts (int): Maximum attempts
        
    Returns:
        list: List of prime factors
    """
    return shor_prime_factorize(N, max_attempts)

def verify_prime_factors(N, factors):
    """Verify that the prime factors are correct."""
    print(f"\n🔍 PRIME FACTOR VERIFICATION")
    print("-" * 40)
    print(f"Original number: {N}")
    
    if isinstance(factors, (list, tuple)):
        if len(factors) == 0:
            print("❌ No factors provided")
            return False
        
        factors_str = ' × '.join(map(str, factors))
        print(f"Prime factors: {factors_str}")
        
        # Calculate product
        product = math.prod(factors) if factors else 0
        print(f"Product: {product}")
        
        if product == N:
            print("✅ VERIFICATION PASSED")
            
            # Check if all factors are prime
            all_prime = True
            for factor in factors:
                if factor <= 1:
                    print(f"❌ Invalid factor: {factor}")
                    all_prime = False
                elif not is_prime(factor):
                    print(f"❌ Factor {factor} is not prime")
                    all_prime = False
                else:
                    print(f"✅ Factor {factor} is prime")
            
            if all_prime:
                print("🎯 COMPLETE PRIME FACTORIZATION VERIFIED")
                return True
            else:
                print("⚠️  Some factors are not prime")
                return False
        else:
            print("❌ VERIFICATION FAILED - Product doesn't match")
            return False
    else:
        # Handle single factor or old format
        print(f"Factor: {factors}")
        if factors == N:
            if is_prime(N):
                print("✅ Number is prime")
                return True
            else:
                print("⚠️  Number is composite but returned as single factor")
                return False
        else:
            print("❌ Factor doesn't match original number")
            return False

def interactive_test():
    """Interactive testing interface."""
    print("🧪 MANUAL PRIME FACTORING VERIFICATION TOOL")
    print("=" * 60)
    print("This tool lets you manually test and verify each factoring method.")
    print()
    
    while True:
        try:
            print("\n" + "="*60)
            user_input = input("Enter a number to factor (or 'quit' to exit): ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("👋 Goodbye!")
                break
            
            try:
                N = int(user_input)
                if N < 2:
                    print("❌ Please enter a number ≥ 2")
                    continue
            except ValueError:
                print("❌ Please enter a valid integer")
                continue
            
            print(f"\n🎯 TESTING FACTORIZATION OF {N}")
            print(f"Binary representation: {bin(N)}")
            print(f"Bit length: {N.bit_length()} bits")
            
            # Ask which method to test
            print("\nWhich method would you like to test?")
            print("1. Brute Force only")
            print("2. Shor's Algorithm only") 
            print("3. Both methods (with timing)")
            
            choice = input("Enter choice (1/2/3): ").strip()
            
            if choice == '1':
                # Brute force only
                start_time = time.time()
                bf_factors = brute_force_factorize_verbose(N)
                bf_time = time.time() - start_time
                
                print(f"\n⏱️  Brute force took: {bf_time:.6f} seconds")
                verify_prime_factors(N, bf_factors)
                
            elif choice == '2':
                # Shor's algorithm only
                start_time = time.time()
                shor_factors = shor_factorize_verbose(N)
                shor_time = time.time() - start_time
                
                print(f"\n⏱️  Shor's algorithm took: {shor_time:.6f} seconds")
                if shor_factors:
                    verify_prime_factors(N, shor_factors)
                else:
                    print("❌ Shor's algorithm failed to find factors")
                
            elif choice == '3':
                # Both methods
                print(f"\n🏁 RACING: Brute Force vs Shor's Algorithm")
                print("=" * 60)
                
                # Brute force
                start_time = time.time()
                bf_factors = brute_force_factorize_verbose(N)
                bf_time = time.time() - start_time
                
                # Shor's algorithm
                start_time = time.time()
                shor_factors = shor_factorize_verbose(N)
                shor_time = time.time() - start_time
                
                # Compare results
                print(f"\n📊 COMPARISON RESULTS")
                print("-" * 40)
                bf_str = ' × '.join(map(str, bf_factors)) if bf_factors else "FAILED"
                print(f"Brute Force: {bf_time:.6f}s → {bf_str}")
                
                if shor_factors:
                    shor_str = ' × '.join(map(str, shor_factors))
                    print(f"Shor's Algo:  {shor_time:.6f}s → {shor_str}")
                    
                    if shor_time > 0:
                        speedup = bf_time / shor_time
                        if speedup > 1:
                            print(f"🚀 Shor's algorithm was {speedup:.2f}x faster")
                        else:
                            print(f"🐌 Brute force was {1/speedup:.2f}x faster")
                else:
                    print(f"Shor's Algo:  {shor_time:.6f}s → FAILED")
                
                # Verify both results
                print(f"\n🔍 VERIFICATION")
                print("Brute Force:")
                verify_prime_factors(N, bf_factors)
                
                if shor_factors:
                    print("\nShor's Algorithm:")
                    verify_prime_factors(N, shor_factors)
            
            else:
                print("❌ Invalid choice. Please enter 1, 2, or 3.")
                continue
            
            # Ask if user wants to continue
            continue_test = input("\nTest another number? (y/n): ").strip().lower()
            if continue_test not in ['y', 'yes']:
                print("👋 Testing complete!")
                break
                
        except KeyboardInterrupt:
            print("\n\n👋 Testing interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            continue

if __name__ == "__main__":
    interactive_test()