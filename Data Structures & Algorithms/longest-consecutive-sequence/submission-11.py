class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums = sorted(nums)
        i = 0
        res, count = 1, 1
        while i + 1 < len(nums):
            while (i + 1 < len(nums)) and (nums[i+1] == nums[i] or nums[i+1] == nums[i] + 1):
                if nums[i+1] == nums[i]:
                    i += 1
                    continue
                count += 1
                res = max(count, res)
                i += 1
            count = 1
            i += 1
        return res