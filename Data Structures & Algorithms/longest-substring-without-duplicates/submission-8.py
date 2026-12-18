class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, res = 0, 0
        unique = set()
        for r in range(len(s)):
            while s[r] in unique:
                unique.remove(s[l])
                l += 1
            else:
                length = r - l + 1
                res = max(res, length)
                unique.add(s[r])
        return res
