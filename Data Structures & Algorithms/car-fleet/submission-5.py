class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = [[p, s] for p, s in zip(position, speed)]
        pair.sort(reverse=True)
        stack = []
        for p, s in pair:
            if stack and stack[-1] >= (target - p) / s:
                continue
            stack.append((target - p) / s)
        return len(stack)