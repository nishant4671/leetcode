class Solution:
    def countSubIslands(self, grid1: list[list[int]], grid2: list[list[int]]) -> int:
        m, n = len(grid2), len(grid2[0])
        
        def dfs(r, c):
            if r < 0 or c < 0 or r >= m or c >= n or grid2[r][c] == 0:
                return True
            
            grid2[r][c] = 0
            
            is_sub = grid1[r][c] == 1
            
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                if not dfs(r + dr, c + dc):
                    is_sub = False
                    
            return is_sub

        count = 0
        for i in range(m):
            for j in range(n):
                if grid2[i][j] == 1:
                    if dfs(i, j):
                        count += 1
        return count