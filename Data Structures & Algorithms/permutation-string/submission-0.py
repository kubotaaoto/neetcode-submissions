class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count1 = {}
        for c in s1:
            count1[c] = 1 + count1.get(c, 0)
        for i in range(len(s2)):
            count2 = {}
            j = i
            while j - i < len(s1) and j < len(s2):
                count2[s2[j]] = 1 + count2.get(s2[j], 0)
                j += 1
            if count1 == count2:
                return True
        return False
            