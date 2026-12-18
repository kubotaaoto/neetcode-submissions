class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        li = self.store.get(key, [])
        l, r = 0, len(li) - 1
        res = ""
        while l <= r:
            m = (l + r) // 2
            if li[m][1] > timestamp:
                r = m - 1
            else:
                res = li[m][0]
                l = m + 1
        return res

















