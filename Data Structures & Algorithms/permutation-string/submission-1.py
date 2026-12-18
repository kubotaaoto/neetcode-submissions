class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count1 = defaultdict(int)
        for c in s1:
            count1[c] += 1
        for i in range(len(s2)):
            count2 = defaultdict(int)
            j = i
            while j < len(s2) and j - i < len(s1):
                count2[s2[j]] += 1
                j += 1
            if count1 == count2:
                return True
        return False