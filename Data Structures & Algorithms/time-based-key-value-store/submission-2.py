class TimeMap:
    # time-based key-value data structure
    # can store multiple vals for the same key at diff time stamps
    # retrieve key's value at certain time

    # timestamp should NOT be 
    def __init__(self):
        self.timeMap = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timeMap[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        lo, hi = 0, len(self.timeMap[key]) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if self.timeMap[key][mid][0] > timestamp:
                hi = mid - 1
            elif self.timeMap[key][mid][0] < timestamp:
                lo = mid + 1
            else:
                while mid != len(self.timeMap[key]) - 1 and self.timeMap[key][mid] == timestamp:
                    mid += 1
                return self.timeMap[key][mid][1]
        return self.timeMap[key][hi][1] if hi >= 0 else ""