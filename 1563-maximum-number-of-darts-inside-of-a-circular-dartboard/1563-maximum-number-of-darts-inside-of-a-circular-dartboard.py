class Solution:
    def numPoints(self, darts, r):
        import math
        n = len(darts)
        if n == 0:
            return 0
        r2 = r * r
        best = 1
        for i in range(n):
            xi, yi = darts[i]
            cnt = 0
            for x, y in darts:
                if (x - xi) ** 2 + (y - yi) ** 2 <= r2 + 1e-7:
                    cnt += 1
            if cnt > best:
                best = cnt
        for i in range(n):
            xi, yi = darts[i]
            for j in range(i + 1, n):
                xj, yj = darts[j]
                dx = xj - xi
                dy = yj - yi
                d2 = dx * dx + dy * dy
                d = math.sqrt(d2)
                if d > 2 * r + 1e-7:
                    continue
                mx = (xi + xj) / 2.0
                my = (yi + yj) / 2.0
                h = math.sqrt(max(r2 - (d / 2.0) ** 2, 0.0))
                ux = -dy / d
                uy = dx / d
                for sign in (1, -1):
                    cx = mx + sign * h * ux
                    cy = my + sign * h * uy
                    cnt = 0
                    for x, y in darts:
                        if (x - cx) ** 2 + (y - cy) ** 2 <= r2 + 1e-7:
                            cnt += 1
                    if cnt > best:
                        best = cnt
        return best