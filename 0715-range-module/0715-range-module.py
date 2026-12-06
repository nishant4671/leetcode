import bisect

class RangeModule:
    def __init__(self):
        self.intervals = []

    def addRange(self, left: int, right: int) -> None:
        new = []
        i = 0
        n = len(self.intervals)
        while i < n and self.intervals[i][1] < left:
            new.append(self.intervals[i])
            i += 1
        while i < n and self.intervals[i][0] <= right:
            left = min(left, self.intervals[i][0])
            right = max(right, self.intervals[i][1])
            i += 1
        new.append([left, right])
        while i < n:
            new.append(self.intervals[i])
            i += 1
        self.intervals = new

    def queryRange(self, left: int, right: int) -> bool:
        idx = bisect.bisect_right(self.intervals, [left, float('inf')]) - 1
        if idx >= 0:
            interval = self.intervals[idx]
            return interval[0] <= left and interval[1] >= right
        return False

    def removeRange(self, left: int, right: int) -> None:
        new = []
        i = 0
        n = len(self.intervals)
        while i < n and self.intervals[i][1] <= left:
            new.append(self.intervals[i])
            i += 1
        while i < n and self.intervals[i][0] < right:
            if self.intervals[i][0] < left:
                new.append([self.intervals[i][0], left])
            if self.intervals[i][1] > right:
                new.append([right, self.intervals[i][1]])
            i += 1
        while i < n:
            new.append(self.intervals[i])
            i += 1
        self.intervals = new