class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, res = 0, 0
        charMap = defaultdict(int)
        for r in range(len(s)):
            charMap[s[r]] += 1
            while r and (r-l+1) - max(charMap.values()) > k:
                charMap[s[l]] -= 1
                l += 1
            res = max(res, r-l+1)
        return res