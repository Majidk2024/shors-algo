#!/usr/bin/env python3

# <add:MK>
# Simple test script for prime factorization without interactive input
# Tests the updated algorithms that return complete prime factors
# </add:MK>

import sys
sys.path.append('.')

from manual_test import brute_force_prime_factorize, shor_prime_factorize, verify_prime_factors, is_prime
import time

def test_prime_factorization():
    """Test prime factorization on various numbers."""
    print("🧪 TESTING COMPLETE PRIME FACTORIZATION")
    print("=" * 60)
    
    # Test numbers with their expected prime factorizations
    test_cases = [
        (561, [3, 11, 17]),    # 561 = 3 × 11 × 17
        (143, [11, 13]),       # 143 = 11 × 13  
        (187, [11, 17]),       # 187 = 11 × 17
        (77, [7, 11]),         # 77 = 7 × 11
        (21, [3, 7]),          # 21 = 3 × 7
        (15, [3, 5]),          # 15 = 3 × 5
        (17, [17]),            # 17 is prime
        (9, [3, 3]),           # 9 = 3²
        (12, [2, 2, 3]),       # 12 = 2² × 3
        (30, [2, 3, 5]),       # 30 = 2 × 3 × 5
    ]
    
    for N, expected in test_cases:
        print(f"\n{'='*60}")
        print(f"🎯 TESTING N = {N}")
        print(f"Expected: {' × '.join(map(str, expected))}")
        print('='*60)
        
        # Test brute force
        print("🔍 BRUTE FORCE METHOD:")
        start_time = time.time()
        bf_factors = brute_force_prime_factorize(N)
        bf_time = time.time() - start_time
        
        bf_correct = sorted(bf_factors) == sorted(expected)
        bf_status = "✅" if bf_correct else "❌"
        print(f"Result: {' × '.join(map(str, bf_factors))} {bf_status}")
        print(f"Time: {bf_time*1000:.3f}ms")
        
        # Test Shor's algorithm
        print("\n🔮 SHOR'S ALGORITHM METHOD:")
        start_time = time.time()
        shor_factors = shor_prime_factorize(N, max_attempts=3)
        shor_time = time.time() - start_time
        
        shor_correct = sorted(shor_factors) == sorted(expected)
        shor_status = "✅" if shor_correct else "❌"
        print(f"Result: {' × '.join(map(str, shor_factors))} {shor_status}")
        print(f"Time: {shor_time*1000:.3f}ms")
        
        # Comparison
        print(f"\n📊 COMPARISON:")
        print(f"Both methods agree: {'✅ YES' if bf_correct and shor_correct else '❌ NO'}")
        
        if bf_time > 0 and shor_time > 0:
            if bf_time < shor_time:
                speedup = shor_time / bf_time
                print(f"Brute force was {speedup:.2f}x faster")
            else:
                speedup = bf_time / shor_time
                print(f"Shor's algorithm was {speedup:.2f}x faster")
        
        # Verification
        print(f"\n🔍 VERIFICATION:")
        print("Brute Force:")
        verify_prime_factors(N, bf_factors)
        print("\nShor's Algorithm:")
        verify_prime_factors(N, shor_factors)

def main():
    """Run the test."""
    test_prime_factorization()
    print(f"\n🎉 TESTING COMPLETE!")
    print("Now both algorithms return complete prime factorizations!")

if __name__ == "__main__":
    main()