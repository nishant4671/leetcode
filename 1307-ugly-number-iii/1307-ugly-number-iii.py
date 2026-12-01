class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        
        import math

        # Helper function to compute Least Common Multiple (LCM)
        # LCM(x, y) = (x * y) / GCD(x, y)
        # To prevent potential overflow if x * y is very large in languages
        # with fixed-size integers, it's safer to compute as (x // GCD(x, y)) * y.
        # Python's integers handle arbitrary size, so explicit overflow
        # checks during calculation are not strictly necessary for Python.
        def lcm(x: int, y: int) -> int:
            # As per constraints, a, b, c are always >= 1, so x, y will not be 0.
            return (x // math.gcd(x, y)) * y

        # Precompute LCMs for pairs and triples to use in the Inclusion-Exclusion Principle.
        # These values can be large (up to 10^18 based on a*b*c <= 10^18),
        # but Python's arbitrary-precision integers handle them without issue.
        l_ab = lcm(a, b)
        l_ac = lcm(a, c)
        l_bc = lcm(b, c)
        
        # lcm(a, b, c) = lcm(lcm(a, b), c)
        l_abc = lcm(l_ab, c)

        # Function to count the number of ugly numbers less than or equal to 'num'.
        # Uses the Principle of Inclusion-Exclusion:
        # count(num) = (num//a + num//b + num//c)
        #            - (num//lcm(a,b) + num//lcm(a,c) + num//lcm(b,c))
        #            + (num//lcm(a,b,c))
        def count_ugly_numbers_up_to(num: int) -> int:
            # Count multiples of a, b, and c
            count_a = num // a
            count_b = num // b
            count_c = num // c

            # Subtract multiples of LCMs of pairs (to correct for double counting)
            count_ab = num // l_ab
            count_ac = num // l_ac
            count_bc = num // l_bc
            
            # Add back multiples of LCM of triple (to correct for over-subtraction)
            count_abc = num // l_abc

            # Total ugly numbers up to 'num'
            total = count_a + count_b + count_c - count_ab - count_ac - count_bc + count_abc
            return total

        # Binary search for the nth ugly number.
        # The search space for the result is [1, 2 * 10^9] as per problem constraints.
        low = 1
        high = 2 * 10**9 
        
        ans = high # Initialize ans with an upper bound. This will be updated to the smallest valid number.

        while low <= high:
            mid = low + (high - low) // 2 # Calculate mid-point to prevent potential overflow (though not an issue for Python)
            
            # If there are 'n' or more ugly numbers up to 'mid', then 'mid' could be our answer.
            # We try to find a smaller answer by searching in the lower half.
            if count_ugly_numbers_up_to(mid) >= n:
                ans = mid
                high = mid - 1
            # If there are fewer than 'n' ugly numbers up to 'mid', then 'mid' is too small.
            # We need to search in the upper half.
            else:
                low = mid + 1
        
        return ans