class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        anag1 = {}
        for c in s1:
            anag1[c] = 1 + anag1.get(c, 0)
        for i in range(len(s2) - len(s1) + 1):
            anag2 = {}
            for j in range(len(s1)):
                anag2[s2[i + j]] = 1 + anag2.get(s2[i + j], 0)
            if anag1 == anag2:
                return True
        return False

