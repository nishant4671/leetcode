import collections

class Solution:
    def numBusesToDestination(self, routes, source, target):
        if source == target:
            return 0
        stop_to_buses = collections.defaultdict(list)
        for i, r in enumerate(routes):
            for s in r:
                stop_to_buses[s].append(i)
        if source not in stop_to_buses or target not in stop_to_buses:
            return -1
        visited_buses = set()
        q = collections.deque()
        for b in stop_to_buses[source]:
            visited_buses.add(b)
            q.append((b, 1))
        while q:
            bus, depth = q.popleft()
            for stop in routes[bus]:
                if stop == target:
                    return depth
                for nb in stop_to_buses[stop]:
                    if nb not in visited_buses:
                        visited_buses.add(nb)
                        q.append((nb, depth + 1))
                stop_to_buses[stop].clear()
        return -1