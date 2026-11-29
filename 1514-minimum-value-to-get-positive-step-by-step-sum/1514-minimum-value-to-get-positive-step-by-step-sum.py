class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        # current_sum keeps track of the running sum, assuming an initial startValue of 0.
        current_sum = 0
        
        # min_prefix_sum stores the minimum value current_sum ever reaches.
        # It is initialized to 0 because if all numbers in nums are positive,
        # the running sum will never drop below 0 (if starting from 0).
        # This handles the case where startValue must be at least 1 even if no
        # negative numbers are present.
        min_prefix_sum = 0 

        for num in nums:
            current_sum += num
            # Update min_prefix_sum if the current running sum is smaller.
            min_prefix_sum = min(min_prefix_sum, current_sum)
        
        # Let 'S' be the startValue.
        # For any prefix sum 'P_k' (calculated as if startValue was 0),
        # the actual running sum will be S + P_k.
        # We require S + P_k >= 1 for all k.
        # This means S + min_prefix_sum >= 1.
        # Therefore, S >= 1 - min_prefix_sum.
        
        # Additionally, the problem states that startValue must be a positive integer,
        # which means S >= 1.
        
        # Combining these two conditions, the minimum valid startValue is
        # the maximum of 1 and (1 - min_prefix_sum).
        return max(1, 1 - min_prefix_sum)