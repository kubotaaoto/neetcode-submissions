class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setN = set(nums)
        res = 0
        for i in range(len(nums)):
            if nums[i] - 1 in setN:
                continue
            length = 1
            while nums[i] + length in setN:
                length += 1
            res = max(res, length)
        return res