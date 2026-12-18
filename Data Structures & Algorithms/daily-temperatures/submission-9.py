class Solution:#24
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)
        for idx, tmp in enumerate(temperatures):
            while stack and stack[-1][1] < tmp:
                res[stack[-1][0]] = idx - stack[-1][0]
                stack.pop()
            stack.append([idx, tmp])
        return res