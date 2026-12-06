class Solution:
    def validArrangement(self, pairs):
        from collections import defaultdict
        adj = defaultdict(list)
        indeg = defaultdict(int)
        outdeg = defaultdict(int)
        for a, b in pairs:
            adj[a].append((b, [a, b]))
            outdeg[a] += 1
            indeg[b] += 1
        start = None
        for node in outdeg:
            if outdeg[node] - indeg.get(node, 0) == 1:
                start = node
                break
        if start is None:
            start = pairs[0][0]
        stack = [(start, None)]
        res = []
        while stack:
            v, edge = stack[-1]
            if adj[v]:
                nxt, nxt_edge = adj[v].pop()
                stack.append((nxt, nxt_edge))
            else:
                stack.pop()
                if edge is not None:
                    res.append(edge)
        return res[::-1]