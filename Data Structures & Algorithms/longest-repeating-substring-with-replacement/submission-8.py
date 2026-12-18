class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, res =0, 0
        count = defaultdict(int)
        for r in range(len(s)):
            count[s[r]] += 1
            length = r - l + 1
            if length - max(count.values()) <= k:
                res = max(res, length)
            else:
                count[s[l]] -= 1
                l += 1
        if r - l <= res:
            return res
        while l < r:
            length = r - l + 1
            if length - max(count) <= k:
                res = max(res, length)
            l += 1
            count[s[l]] -= 1
        return res