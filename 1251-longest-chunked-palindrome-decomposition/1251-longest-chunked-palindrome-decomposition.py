class Solution:
    def longestDecomposition(self, text: str) -> int:
        n = len(text)
        l, r = 0, n - 1
        ans = 0
        while l < r:
            found = False
            max_len = (r - l + 1) // 2
            for length in range(1, max_len + 1):
                if text[l:l+length] == text[r-length+1:r+1]:
                    ans += 2
                    l += length
                    r -= length
                    found = True
                    break
            if not found:
                break
        if l <= r:
            ans += 1
        return ans