class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        count1, count2 = defaultdict(int), defaultdict(int)
        for c in s1:
            count1[c] += 1
        for i in range(len(s1)):
            count2[s2[i]] += 1
        l = 0
        for r in range(len(s1) - 1, len(s2)):
            if r != len(s1) - 1:
                count2[s2[r]] += 1
            for key in count1:
                if count1[key] != count2[key]:
                    break
            else:
                return True
            count2[s2[l]] -= 1
            l += 1
        return False

                