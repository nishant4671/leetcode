class Solution:
    def maxNumber(self, nums1, nums2, k):
        # Helper to get maximum subsequence of length t from array arr
        def max_subseq(arr, t):
            drop = len(arr) - t
            stack = []
            for num in arr:
                while drop and stack and stack[-1] < num:
                    stack.pop()
                    drop -= 1
                stack.append(num)
            return stack[:t]

        # Helper to merge two subsequences into the lexicographically largest result
        def merge(a, b):
            res = []
            i = j = 0
            while i < len(a) or j < len(b):
                # Choose from a if a[i:] > b[j:] lexicographically
                if a[i:] > b[j:]:
                    res.append(a[i])
                    i += 1
                else:
                    res.append(b[j])
                    j += 1
            return res

        best = []
        m, n = len(nums1), len(nums2)
        start = max(0, k - n)
        end = min(k, m)
        for i in range(start, end + 1):
            part1 = max_subseq(nums1, i)
            part2 = max_subseq(nums2, k - i)
            candidate = merge(part1, part2)
            if candidate > best:
                best = candidate
        return best