class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)
        from functools import lru_cache

        @lru_cache(None)
        def dfs(i: int, j: int, d: int) -> bool:
            if i == n and j == m:
                return d == 0
            # numbers from s1
            if i < n and s1[i].isdigit():
                val = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])
                    if dfs(k + 1, j, d + val):
                        return True
            # numbers from s2
            if j < m and s2[j].isdigit():
                val = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    val = val * 10 + int(s2[k])
                    if dfs(i, k + 1, d - val):
                        return True
            # letters matching
            if i < n and s1[i].isalpha() and j < m and s2[j].isalpha():
                if d == 0 and s1[i] == s2[j]:
                    if dfs(i + 1, j + 1, d):
                        return True
            if i < n and s1[i].isalpha() and d < 0:
                if dfs(i + 1, j, d + 1):
                    return True
            if j < m and s2[j].isalpha() and d > 0:
                if dfs(i, j + 1, d - 1):
                    return True
            return False

        return dfs(0, 0, 0)