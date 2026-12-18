class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       mapN = {}
       for i in range(len(nums)):
        if target - nums[i] in mapN:
            return [mapN[target - nums[i]], i]
        else:
            mapN[nums[i]] = i
