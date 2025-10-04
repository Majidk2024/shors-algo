# <add:MK>
# Debug script to test the classical shortcuts more thoroughly
# </add:MK>

import random
import math

def test_classical_shortcuts_debug():
    """Debug the classical shortcuts for N=15."""
    N = 15
    print(f"🔍 Debugging classical shortcuts for N = {N}")
    print(f"Factors of {N}: 3, 5")
    print()
    
    # Test multiple random values of a
    successful_shortcuts = 0
    total_attempts = 20
    
    for i in range(total_attempts):
        a = random.randint(2, N - 1)
        gcd_result = math.gcd(a, N)
        
        print(f"Attempt {i+1:2d}: a = {a:2d}, gcd({a}, {N}) = {gcd_result}")
        
        if gcd_result > 1:
            factor1 = gcd_result
            factor2 = N // gcd_result
            print(f"           ✅ Found factors: {N} = {factor1} × {factor2}")
            successful_shortcuts += 1
        else:
            print(f"           ❌ No common factor")
    
    print()
    print(f"📊 Classical shortcuts success rate: {successful_shortcuts}/{total_attempts} ({successful_shortcuts/total_attempts*100:.1f}%)")
    
    # Show which values of a work
    print(f"\n🎯 Values of a that work for N = {N}:")
    working_values = []
    for a in range(2, N):
        if math.gcd(a, N) > 1:
            working_values.append(a)
    
    print(f"Working values: {working_values}")
    print(f"Total working values: {len(working_values)} out of {N-2} possible")
    print(f"Probability of success: {len(working_values)/(N-2)*100:.1f}%")

if __name__ == "__main__":
    test_classical_shortcuts_debug()