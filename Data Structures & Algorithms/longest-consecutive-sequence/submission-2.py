class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setN = set(nums)
        longest = 0
        for i in range(len(nums)):
            if (nums[i] - 1) not in setN:
                length = 1
                j = 1
                while (nums[i] + j) in setN:
                    length += 1
                    j += 1 
                longest = max(longest, length)
        return longest
            