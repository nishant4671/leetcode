class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        
        def sumSubarrayMins(A):
            stack = []
            left = [0] * n
            for i in range(n):
                while stack and A[stack[-1]] >= A[i]:
                    stack.pop()
                left[i] = i - stack[-1] if stack else i + 1
                stack.append(i)
            
            stack = []
            right = [0] * n
            for i in range(n - 1, -1, -1):
                while stack and A[stack[-1]] > A[i]:
                    stack.pop()
                right[i] = stack[-1] - i if stack else n - i
                stack.append(i)
                
            return sum(A[i] * left[i] * right[i] for i in range(n))

        def sumSubarrayMaxs(A):
            stack = []
            left = [0] * n
            for i in range(n):
                while stack and A[stack[-1]] <= A[i]:
                    stack.pop()
                left[i] = i - stack[-1] if stack else i + 1
                stack.append(i)
            
            stack = []
            right = [0] * n
            for i in range(n - 1, -1, -1):
                while stack and A[stack[-1]] < A[i]:
                    stack.pop()
                right[i] = stack[-1] - i if stack else n - i
                stack.append(i)
                
            return sum(A[i] * left[i] * right[i] for i in range(n))

        return sumSubarrayMaxs(nums) - sumSubarrayMins(nums)