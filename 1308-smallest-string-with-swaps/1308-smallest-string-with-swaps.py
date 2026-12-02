class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))

        def find(i):
            if parent[i] == i:
                return i
            parent[i] = find(parent[i])
            return parent[i]

        def union(i, j):
            root_i = find(i)
            root_j = find(j)
            if root_i != root_j:
                parent[root_i] = root_j

        for u, v in pairs:
            union(u, v)

        from collections import defaultdict
        
        components = defaultdict(list)
        for i in range(len(s)):
            components[find(i)].append(i)

        res = list(s)
        for root, indices in components.items():
            chars = sorted([s[i] for i in indices])
            indices.sort()
            for i, c in zip(indices, chars):
                res[i] = c

        return "".join(res)